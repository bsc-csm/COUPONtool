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
import sys
sys.path.append('..')

def writeInputsMesh(inputFile, eltyp, order, leGlob, le, ne):

    inputFile.write(f'lc_S = {leGlob};\n')
    inputFile.write(f'le = {le};\n')
    inputFile.write(f'nep = {ne};\n')
    inputFile.write(f'order = {order};\n')
    if order == 1:
        if eltyp == 'tri03':
            inputFile.write(f'eltyp = {2};\n')
        elif eltyp == 'qua04':
            inputFile.write(f'eltyp = {3};\n')
        elif eltyp == 'tet04':
            inputFile.write(f'eltyp = {4};\n')
        elif eltyp == 'hex08':
            inputFile.write(f'eltyp = {5};\n')
        elif eltyp == 'pri06':
            inputFile.write(f'eltyp = {6};\n')
        elif eltyp == 'pyr05':
            inputFile.write(f'eltyp = {7};\n')
        else:
            raise ValueError(f"Unsupported element type '{eltyp}' for order {order}.")
            
    elif order == 2:
        raise ValueError(f"Element type not programmed '{eltyp}' for order {order}.")
