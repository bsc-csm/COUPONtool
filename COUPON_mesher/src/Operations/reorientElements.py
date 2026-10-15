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

def reorient_hex08_radial(input_file, output_file, center_z):
    """
    Reorient Alya Hex8 elements so local xi3 points radially outward.

    Assumptions
    -----------
    - Cylindrical curvature in the XZ plane.
    - Cylinder axis parallel to Y, with center at (0, center_z).
    - Conventional Hex8 numbering:
        nodes 1-4: inner radial face
        nodes 5-8: outer radial face
    - All volume elements are Hex8.

    Parameters
    ----------
    input_file : str or Path
        Original Alya .geo.dat file.
    output_file : str or Path
        Reoriented Alya .geo.dat file.
    center_z : float
        Z coordinate of the cylinder center.
    """

    import numpy as np
    from itertools import permutations, product

    ref = np.array([
        [-1, -1, -1], [ 1, -1, -1],
        [ 1,  1, -1], [-1,  1, -1],
        [-1, -1,  1], [ 1, -1,  1],
        [ 1,  1,  1], [-1,  1,  1]
    ])

    lookup = {tuple(v): i for i, v in enumerate(ref)}
    dN = ref / 8.0

    # All cube connectivity permutations
    perms = set()
    for axes in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            p = tuple(
                lookup[tuple(ref[i, list(axes)] * signs)]
                for i in range(8)
            )
            perms.add(p)

    with open(input_file) as f:
        lines = f.readlines()

    def section(name):
        start = next(
            i for i, s in enumerate(lines)
            if s.strip() == name
        )
        end = next(
            i for i in range(start + 1, len(lines))
            if lines[i].strip() == "END_" + name
        )
        return start, end

    # Read coordinates
    a, b = section("COORDINATES")
    xyz = {}

    for line in lines[a+1:b]:
        v = line.split()
        if v:
            xyz[int(v[0])] = np.array(
                list(map(float, v[1:4]))
            )

    # Reorient connectivity
    a, b = section("ELEMENTS")
    new_elements = []

    for line in lines[a+1:b]:

        v = line.split()
        if not v:
            new_elements.append(line)
            continue

        eid = int(v[0])
        nodes = list(map(int, v[1:]))

        if len(nodes) != 8:
            raise ValueError(f"Element {eid} is not Hex8")

        X = np.array([xyz[n] for n in nodes])

        # Radial distances
        r = np.hypot(X[:, 0], X[:, 2] - center_z)
        order = np.argsort(r)

        inner = set(order[:4])
        outer = set(order[4:])

        if r[order[4]] - r[order[3]] <= 1e-9:
            raise ValueError(
                f"Element {eid}: radial faces not distinguishable"
            )

        # Outward radial direction
        xc = X.mean(axis=0)
        er = np.array([xc[0], 0.0, xc[2] - center_z])
        er /= np.linalg.norm(er)

        best = None
        best_score = -np.inf

        for p in perms:

            if set(p[:4]) != inner:
                continue
            if set(p[4:]) != outer:
                continue

            Q = X[list(p)]

            # Jacobian at element center
            J = Q.T @ dN
            detJ = np.linalg.det(J)

            if detJ <= 1e-12:
                continue

            g1, g2, g3 = J.T

            alignment = np.dot(g3, er) / np.linalg.norm(g3)

            if alignment < 0.9:
                continue

            # Prefer local xi1 along X and xi2 along Y
            score = (
                g1[0] / np.linalg.norm(g1)
                + g2[1] / np.linalg.norm(g2)
            )

            if score > best_score:
                best_score = score
                best = p

        if best is None:
            raise ValueError(
                f"Element {eid}: no valid radial orientation"
            )

        new_nodes = [nodes[k] for k in best]

        new_elements.append(
            f"{eid} " + " ".join(map(str, new_nodes)) + "\n"
        )

    lines[a+1:b] = new_elements

    with open(output_file, "w") as f:
        f.writelines(lines)
