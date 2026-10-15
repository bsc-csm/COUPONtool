#!/usr/bin/env python3
#
#  Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)
#
#  This file is part of COUPONtool.
#
#  COUPONtool is free software: you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  COUPONtool is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#  GNU Lesser General Public License for more details.
#
#  You should have received a copy of the GNU Lesser General Public License
#  along with COUPONtool. If not, see <https://www.gnu.org/licenses/>.
#
import argparse
from decimal import Decimal
from xml.sax.saxutils import quoteattr
from pathlib import Path

import numpy as np


def read_cvg_rbo(path: Path):
    """
    Reads an Alya RBO convergence .cvg file like:
      1 step, 2 global it, 3 inner it, 4 time, 5 dt,
      6-8 Ux Uy Uz, 9-11 Vx Vy Vz, 12-14 Ax Ay Az, ...

    Returns:
      step: (n,) int
      time: (n,) float
      disp: (n,3) float
      vel : (n,3) float
      acc : (n,3) float
    """
    rows = []
    with path.open("r", errors="replace") as f:
        for line_number, line in enumerate(f, 1):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split()
            # need at least through acceleration columns
            if len(parts) < 14:
                raise ValueError(f"{path}:{line_number}: expected at least 14 columns")
            # convert all columns to float (step/iters become floats but ok)
            rows.append([float(x.replace("D", "E").replace("d", "e")) for x in parts[:14]])

    if not rows:
        raise RuntimeError(f"No data rows parsed from: {path}")

    data = np.asarray(rows, dtype=float)

    step = data[:, 0].astype(int)      # col 1 (step index from file)
    time = data[:, 3]                 # col 4 (physical time)
    disp = data[:, 5:8]               # cols 6-8
    vel  = data[:, 8:11]              # cols 9-11
    acc  = data[:, 11:14]             # cols 12-14

    return step, time, disp, vel, acc


def make_sphere_points(center, radius, ntheta=64, nphi=32):
    """Triangulated sphere with unique poles and outward-facing triangles.

    ntheta: longitude divisions; nphi: pole-to-pole latitude intervals.
    Geometry remains at the reference center for ParaView Warp By Vector.
    """
    if ntheta < 3 or nphi < 2:
        raise ValueError("ntheta must be >=3 and nphi >=2")
    if not np.isfinite(radius) or radius <= 0 or not np.all(np.isfinite(center)):
        raise ValueError("Center must be finite and radius finite and positive")
    theta = np.arange(ntheta) * (2.0 * np.pi / ntheta)
    phi = np.arange(1, nphi) * (np.pi / nphi)
    rings = np.stack([
        np.sin(phi[:, None]) * np.cos(theta[None, :]),
        np.sin(phi[:, None]) * np.sin(theta[None, :]),
        np.broadcast_to(np.cos(phi[:, None]), (nphi - 1, ntheta)),
    ], axis=-1).reshape(-1, 3)
    unit = np.vstack([[0., 0., 1.], rings, [0., 0., -1.]])
    faces = []
    for j in range(ntheta):
        k = (j + 1) % ntheta
        faces.append((0, 1 + j, 1 + k))
    for i in range(nphi - 2):
        upper = 1 + i * ntheta
        lower = upper + ntheta
        for j in range(ntheta):
            k = (j + 1) % ntheta
            faces.extend([(upper + j, lower + j, lower + k),
                          (upper + j, lower + k, upper + k)])
    south = len(unit) - 1
    last = 1 + (nphi - 2) * ntheta
    for j in range(ntheta):
        faces.append((last + j, south, last + (j + 1) % ntheta))
    conn = np.asarray(faces, dtype=int).reshape(-1)
    offsets = 3 * np.arange(1, len(faces) + 1, dtype=int)
    return np.asarray(center) + radius * unit, conn, offsets


def _array_to_ascii(arr):
    # flatten row-major
    flat = np.asarray(arr).reshape(-1)
    return " ".join(f"{v:.16e}" for v in flat)


def write_vtp_surface(path: Path, points, conn, offsets, disp_vec, vel_vec, acc_vec):
    """
    Writes an ASCII VTK XML PolyData (.vtp) with:
      - Points: sphere surface geometry
      - Polys: outward-facing triangular surface cells
      - PointData: Displacement/Velocity/Acceleration vectors (same on all points)
    """
    npts = points.shape[0]

    # replicate rigid-body vector to all points
    disp = np.tile(disp_vec.reshape(1, 3), (npts, 1))
    vel  = np.tile(vel_vec.reshape(1, 3),  (npts, 1))
    acc  = np.tile(acc_vec.reshape(1, 3),  (npts, 1))

    xml = f"""<?xml version="1.0"?>
<VTKFile type="PolyData" version="0.1" byte_order="LittleEndian">
  <PolyData>
    <Piece NumberOfPoints="{npts}" NumberOfVerts="0" NumberOfLines="0" NumberOfStrips="0" NumberOfPolys="{len(offsets)}">
      <PointData Vectors="Displacement">
        <DataArray type="Float64" Name="Displacement" NumberOfComponents="3" format="ascii">
          {_array_to_ascii(disp)}
        </DataArray>
        <DataArray type="Float64" Name="Velocity" NumberOfComponents="3" format="ascii">
          {_array_to_ascii(vel)}
        </DataArray>
        <DataArray type="Float64" Name="Acceleration" NumberOfComponents="3" format="ascii">
          {_array_to_ascii(acc)}
        </DataArray>
      </PointData>

      <CellData>
      </CellData>

      <Points>
        <DataArray type="Float64" NumberOfComponents="3" format="ascii">
          {_array_to_ascii(points)}
        </DataArray>
      </Points>

      <Polys>
        <DataArray type="Int32" Name="connectivity" format="ascii">
          {" ".join(str(int(i)) for i in conn)}
        </DataArray>
        <DataArray type="Int32" Name="offsets" format="ascii">
          {" ".join(str(int(i)) for i in offsets)}
        </DataArray>
      </Polys>

    </Piece>
  </PolyData>
</VTKFile>
"""
    path.write_text(xml)


def write_pvd(path: Path, timesteps, vtp_files):
    """
    Writes a .pvd collection referencing a list of .vtp files with timesteps.
    """
    lines = [
        '<?xml version="1.0"?>',
        '<VTKFile type="Collection" version="0.1" byte_order="LittleEndian">',
        '  <Collection>',
    ]
    for t, fn in zip(timesteps, vtp_files):
        lines.append(f'    <DataSet timestep="{t}" group="" part="0" file={quoteattr(fn)}/>')

    lines += [
        '  </Collection>',
        '</VTKFile>',
        ''
    ]
    path.write_text("\n".join(lines))


def read_case_times(path: Path, time_set=1, with_tolerance=False):
    """Read an EnSight TIME set; file numbers are not solver step numbers."""
    section = None
    blocks = {}
    block = None
    active = None
    for raw in path.read_text().splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if line.upper() in {"FORMAT", "GEOMETRY", "VARIABLE", "TIME", "FILE"}:
            section = line.upper()
            active = None
            continue
        if section != "TIME":
            continue
        if ":" in line:
            key, value = (part.strip() for part in line.split(":", 1))
            key = key.lower()
            if key == "time set":
                ident = int(value.split()[0])
                if ident in blocks:
                    raise ValueError(f"Duplicate time set: {ident}")
                block = blocks[ident] = {}
                active = None
            elif block is not None:
                block[key] = value.split()
                active = key if key in {"time values", "filename numbers"} else None
        elif active is not None:
            block[active].extend(line.split())

    if time_set not in blocks:
        raise ValueError(f"Time set {time_set} not found in {path}")
    block = blocks[time_set]
    count = int(block["number of steps"][0])
    times = np.array([float(v.replace("D", "E").replace("d", "e"))
                      for v in block["time values"]])
    if count < 1 or len(times) != count:
        raise ValueError("Case time count does not match number of steps")
    if not np.all(np.isfinite(times)) or np.any(np.diff(times) <= 0):
        raise ValueError("Case times must be finite and strictly increasing")
    if "filename numbers" in block:
        numbers = np.array([int(v) for v in block["filename numbers"]])
    else:
        first = int(block["filename start number"][0])
        increment = int(block["filename increment"][0])
        numbers = first + increment * np.arange(count)
    if len(numbers) != count or len(np.unique(numbers)) != count:
        raise ValueError("Case filename numbers must be unique and match time count")
    if with_tolerance:
        # Half a unit in the last printed decimal place: case times are rounded.
        tolerance = np.array([
            0.5 * 10.0 ** Decimal(v.replace("D", "E").replace("d", "e")).as_tuple().exponent
            if float(v.replace("D", "E").replace("d", "e")) != 0 else 0.0
            for v in block["time values"]
        ])
        return numbers, times, tolerance
    return numbers, times


def synchronize_motion(times, disp, vel, acc, target_times, tolerance=None):
    """Match rounded case times to CVG rows; otherwise interpolate within range.

    Retain the final iteration for duplicate CVG times. The output timestamps
    remain the original case times, regardless of which motion rows are used.
    """
    if not np.all(np.isfinite(times)) or np.any(np.diff(times) < 0):
        raise ValueError("CVG times must be finite and nondecreasing")
    keep = np.r_[np.diff(times) != 0, True]
    times = times[keep]
    sample_times = np.array(target_times, dtype=float, copy=True)
    if tolerance is not None:
        tolerance = np.asarray(tolerance)
        right = np.clip(np.searchsorted(times, sample_times), 0, len(times) - 1)
        left = np.maximum(right - 1, 0)
        nearest = np.where(abs(times[left] - sample_times) <= abs(times[right] - sample_times), left, right)
        errors = abs(times[nearest] - sample_times)
        match = errors <= tolerance + 8 * np.finfo(float).eps * np.maximum(abs(sample_times), abs(times[nearest]))
        # Fail if the printed precision cannot identify a unique CVG row.
        low = np.searchsorted(times, sample_times - tolerance, side="left")
        high = np.searchsorted(times, sample_times + tolerance, side="right")
        if np.any(high - low > 1):
            raise ValueError("Case time precision is too low to identify a unique CVG row")
        sample_times[match] = times[nearest[match]]
        print(f"Motion alignment: {np.count_nonzero(match)} matched CVG rows; "
              f"{np.count_nonzero(~match)} interpolated frames.")
    if sample_times.min() < times[0] or sample_times.max() > times[-1]:
        raise ValueError("Case times extend beyond the available CVG motion; no extrapolation performed")
    result = []
    for data in (disp, vel, acc):
        data = data[keep]
        if not np.all(np.isfinite(data)):
            raise ValueError("CVG motion contains nonfinite values")
        result.append(np.column_stack([
            np.interp(sample_times, times, data[:, j]) for j in range(3)
        ]))
    return result


def main():
    ap = argparse.ArgumentParser(
        description="Create a sphere PVD: EnSight case timestamps and interpolated RBO CVG motion. "
                    "Geometry stays at the reference center; use Warp By Vector (Displacement) in ParaView."
    )
    ap.add_argument("--case", required=True, type=Path, help="EnSight .ensi.case file.")
    ap.add_argument("--cvg", required=True, type=Path, help="Rigid-body .sld.cvg motion file.")
    ap.add_argument("--time-set", type=int, default=1)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--steps", "--stride", type=int, default=1,
                    help="Keep every N-th case frame; always include the final frame.")
    ap.add_argument("--center", nargs=3, type=float, required=True)
    ap.add_argument("--radius", type=float, required=True)
    ap.add_argument("--ntheta", type=int, default=64, help="Longitude divisions (>=3).")
    ap.add_argument("--nphi", type=int, default=32, help="Pole-to-pole latitude intervals (>=2).")
    ap.add_argument("--prefix", default="sphere")
    ap.add_argument("--initial-state", nargs=9, type=float,
                    help="State at t=0: UX UY UZ VX VY VZ AX AY AZ. "
                         "If missing from CVG and not supplied, the case's t=0 frame is skipped.")
    args = ap.parse_args()
    if args.steps < 1 or args.ntheta < 3 or args.nphi < 2 or not np.isfinite(args.radius) or args.radius <= 0:
        ap.error("stride must be >=1, ntheta >=3, nphi >=2, and radius finite and positive")
    if not np.all(np.isfinite(args.center)):
        ap.error("center must be finite")
    if not args.prefix or Path(args.prefix).name != args.prefix or args.prefix in {".", ".."}:
        ap.error("prefix must be a filename prefix, without directories")

    numbers, target, tolerance = read_case_times(args.case, args.time_set, with_tolerance=True)
    _, times, disp, vel, acc = read_cvg_rbo(args.cvg)
    if args.initial_state is not None:
        if times[0] <= 0:
            ap.error("--initial-state requires CVG to start after t=0")
        initial = np.array(args.initial_state).reshape(3, 3)
        times = np.r_[0.0, times]
        disp = np.vstack([initial[0], disp])
        vel = np.vstack([initial[1], vel])
        acc = np.vstack([initial[2], acc])
    elif target[0] == 0 and times[0] > 0:
        print("Note: skipping t=0 because CVG has no initial state. "
              "Supply --initial-state to include it.")
        numbers, target, tolerance = numbers[1:], target[1:], tolerance[1:]
    if not len(target):
        ap.error("No case frames have motion data")
    disp, vel, acc = synchronize_motion(times, disp, vel, acc, target, tolerance)
    points, conn, offsets = make_sphere_points(args.center, args.radius, args.ntheta, args.nphi)
    selection = list(range(0, len(target), args.steps))
    if selection[-1] != len(target) - 1:
        selection.append(len(target) - 1)
    args.out.mkdir(parents=True, exist_ok=True)
    names = []
    for i in selection:
        name = f"{args.prefix}_{numbers[i]:06d}.vtp"
        write_vtp_surface(args.out / name, points, conn, offsets, disp[i], vel[i], acc[i])
        names.append(name)
    path = args.out / f"{args.prefix}.pvd"
    write_pvd(path, target[selection], names)
    print(f"Written {len(names)} frames: {path}")
    print("Open the PVD in ParaView and apply Warp By Vector: Displacement, scale factor 1.")


if __name__ == "__main__":
    main()
