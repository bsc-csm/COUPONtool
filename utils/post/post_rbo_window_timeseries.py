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

# Usage
# python3 cvg_to_plane_window_vtp.py \
#   --cvg impact-rbo.cvg \
#   --out plane_output \
#   --center 0.0 0.0 0.0 \
#   --window-size 125 75 \
#   --plane-size 300 300

"""Create a static rectangular plane with a rectangular window for ParaView."""

import argparse
from pathlib import Path

import numpy as np


def read_cvg_steps(path: Path):
    """Read step (column 1) and physical time (column 4) from an Alya .cvg."""
    steps = []
    times = []

    with path.open("r", errors="replace") as stream:
        for line in stream:
            fields = line.strip().split()
            if not fields or line.lstrip().startswith("#") or len(fields) < 4:
                continue
            try:
                steps.append(int(float(fields[0])))
                times.append(float(fields[3]))
            except ValueError:
                continue

    if not steps:
        raise RuntimeError(f"No data rows parsed from: {path}")

    return np.asarray(steps, dtype=int), np.asarray(times, dtype=float)


def make_plane_with_window(center, plane_length, plane_width,
                           window_length, window_width):
    """Build four quadrilaterals forming an XY plane with a centered window."""
    if plane_length <= 0.0 or plane_width <= 0.0:
        raise ValueError("Plane dimensions must be positive")
    if window_length <= 0.0 or window_width <= 0.0:
        raise ValueError("Window dimensions must be positive")
    if window_length >= plane_length or window_width >= plane_width:
        raise ValueError("Window dimensions must be smaller than plane dimensions")

    cx, cy, cz = center
    x0, x1 = cx - plane_length / 2.0, cx + plane_length / 2.0
    y0, y1 = cy - plane_width / 2.0, cy + plane_width / 2.0
    wx0, wx1 = cx - window_length / 2.0, cx + window_length / 2.0
    wy0, wy1 = cy - window_width / 2.0, cy + window_width / 2.0

    # Each strip has its own four points. This simple representation is valid
    # PolyData and leaves the central rectangle empty.
    points = np.asarray([
        [x0,  y0,  cz], [wx0, y0,  cz], [wx0, y1,  cz], [x0,  y1,  cz],
        [wx1, y0,  cz], [x1,  y0,  cz], [x1,  y1,  cz], [wx1, y1,  cz],
        [wx0, y0,  cz], [wx1, y0,  cz], [wx1, wy0, cz], [wx0, wy0, cz],
        [wx0, wy1, cz], [wx1, wy1, cz], [wx1, y1,  cz], [wx0, y1,  cz],
    ], dtype=float)

    connectivity = np.arange(16, dtype=np.int32)
    offsets = np.asarray([4, 8, 12, 16], dtype=np.int32)
    return points, connectivity, offsets


def _ascii_floats(values):
    return " ".join(f"{value:.16e}" for value in np.asarray(values).reshape(-1))


def write_vtp(path: Path, points, connectivity, offsets):
    """Write the static window-frame geometry as VTK PolyData."""
    xml = f'''<?xml version="1.0"?>
<VTKFile type="PolyData" version="0.1" byte_order="LittleEndian">
  <PolyData>
    <Piece NumberOfPoints="{len(points)}" NumberOfVerts="0" NumberOfLines="0" NumberOfStrips="0" NumberOfPolys="{len(offsets)}">
      <Points>
        <DataArray type="Float64" NumberOfComponents="3" format="ascii">
          {_ascii_floats(points)}
        </DataArray>
      </Points>
      <Polys>
        <DataArray type="Int32" Name="connectivity" format="ascii">
          {" ".join(map(str, connectivity))}
        </DataArray>
        <DataArray type="Int32" Name="offsets" format="ascii">
          {" ".join(map(str, offsets))}
        </DataArray>
      </Polys>
    </Piece>
  </PolyData>
</VTKFile>
'''
    path.write_text(xml)


def write_pvd(path: Path, times, vtp_name):
    """Reference the same static VTP geometry at every physical time."""
    lines = [
        '<?xml version="1.0"?>',
        '<VTKFile type="Collection" version="0.1" byte_order="LittleEndian">',
        '  <Collection>',
    ]
    for time in times:
        lines.append(
            f'    <DataSet timestep="{time:.16e}" group="" part="0" file="{vtp_name}"/>'
        )
    lines.extend(['  </Collection>', '</VTKFile>', ''])
    path.write_text("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(
        description="Create a static XY plane with a centered rectangular window as a ParaView PVD/VTP series."
    )
    parser.add_argument("--cvg", required=True, type=Path,
                        help="Alya .cvg file supplying steps and physical times.")
    parser.add_argument("--out", required=True, type=Path,
                        help="Output directory (created if necessary).")
    parser.add_argument("--center", nargs=3, required=True, type=float,
                        metavar=("CX", "CY", "CZ"), help="Window center coordinates.")
    parser.add_argument("--window-size", nargs=2, required=True, type=float,
                        metavar=("LENGTH", "WIDTH"), help="Full window dimensions.")
    parser.add_argument("--plane-size", nargs=2, required=True, type=float,
                        metavar=("LENGTH", "WIDTH"), help="Full plane dimensions.")
    parser.add_argument("--steps", type=int, default=1,
                        help="Keep every N-th time step; the final step is always included.")
    parser.add_argument("--prefix", default="plane_window",
                        help="Output filename prefix (default: plane_window).")
    args = parser.parse_args()

    if args.steps < 1:
        raise SystemExit("ERROR: --steps must be >= 1")

    _, times = read_cvg_steps(args.cvg)
    selected = list(range(0, len(times), args.steps))
    if selected[-1] != len(times) - 1:
        selected.append(len(times) - 1)

    points, connectivity, offsets = make_plane_with_window(
        args.center,
        args.plane_size[0], args.plane_size[1],
        args.window_size[0], args.window_size[1],
    )

    args.out.mkdir(parents=True, exist_ok=True)
    vtp_name = f"{args.prefix}.vtp"
    vtp_path = args.out / vtp_name
    pvd_path = args.out / f"{args.prefix}.pvd"

    write_vtp(vtp_path, points, connectivity, offsets)
    write_pvd(pvd_path, times[selected], vtp_name)

    print(f"Written: {vtp_path}")
    print(f"Written: {pvd_path}")
    print("Open the .pvd in ParaView. The plane remains static at every time step.")


if __name__ == "__main__":
    main()
