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
from math import pi

def writeAlyaKer(
        file,
        geometry,
        params_gen,
        params_sol):
    """
    Alya caseName.ker.dat file
    """

    debug   = bool(params_sol['debug'])
    
    t0      = float(params_sol['t0'])
    tf      = float(params_sol['tf'])
    t1      = float(params_sol.get('t1', tf*0.5))
    
    ux = float(params_sol.get('ux', 0.0))
    uy = float(params_sol.get('uy', 0.0))
    uz = float(params_sol.get('uz', 0.0))
    
    vx = float(params_sol.get('vx', 0.0))
    vy = float(params_sol.get('vy', 0.0))
    vz = float(params_sol.get('vz', 0.0))

    cf       = 0.
    pressure = float(params_sol.get('pressure', 0.0))


    order = 1
    
    stream = open(file, 'w')
    
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('PHYSICAL_PROBLEM\n')
    stream.write('END_PHYSICAL_PROBLEM\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('NUMERICAL_TREATMENT\n')
    stream.write('  MESH\n')
    stream.write('    MULTIPLICATION\n')
    stream.write('      LEVEL= 0\n')
    stream.write('      ELEMENT_NORMAL_MULTIPLICATION: ON\n')
    stream.write('      PARALLELIZATION:               COORDINATES\n')
    stream.write('    END_MULTIPLICATION\n')
    stream.write('    SAVE_ELEMENT_DATA_BASE: OFF\n')
    if order > 1:
        stream.write('    CONSISTENT: ON\n')
    stream.write('  END_MESH\n')
    if order > 1:
        stream.write('  CONSISTENT_PROJECTION\n')
        stream.write('    ALGEBRAIC_SOLVER\n')
        stream.write('      SOLVER: CG\n')
        stream.write('      CONVERGENCE: ITERATIONS= 300, TOLERANCE= 1.0E-10\n')
        stream.write('      PRECONDITIONER: DIAGONAL\n')
        stream.write('    END_ALGEBRAIC_SOLVER\n')
        stream.write('  END_CONSISTENT_PROJECTION\n')
    if geometry == 'open-hole' or geometry == 'open-hole-two-regions':
        stream.write('  DISCRETE_FUNCTIONS\n')
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DISPL, DIMENSIONS= 3\n')
        stream.write('      TIME_SHAPE: SMOOTH\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0\n')
        stream.write(f'        {tf}  {ux} 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
        stream.write('  END_DISCRETE_FUNCTIONS\n')
    elif geometry == 'open-hole-two-regions-symm':
        stream.write('  DISCRETE_FUNCTIONS\n')
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  VELOC, DIMENSIONS= 3\n')
        stream.write('      TIME_SHAPE: SMOOTH\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        3\n')
        stream.write(f'        {t0}  {0.0} {0.0} {0.0}\n')
        stream.write(f'        {t1}  {vx} {vy} {vz}\n')
        stream.write(f'        {tf}  {vx} {vy} {vz}\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
        stream.write('  END_DISCRETE_FUNCTIONS\n')
    elif geometry == 'pan-flat' or geometry == 'pan-singly-curved' or geometry == 'pan-doubly-curved':
        stream.write('  DISCRETE_FUNCTIONS\n')
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DISPL, DIMENSIONS= 3\n')
        stream.write('      TIME_SHAPE: SMOOTH\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0\n')
        stream.write(f'        {tf}  {ux} {uy} {uz}\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
        stream.write('  END_DISCRETE_FUNCTIONS\n')
    stream.write('END_NUMERICAL_TREATMENT\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('OUTPUT_&_POST_PROCESS\n')
    if debug:
        stream.write('  ON_LAST_MESH\n')
        stream.write('  STEPS= 1e6\n')
    else:
        stream.write('  ON_LAST_MESH\n')
        stream.write('  STEPS= 5e4\n')
       #stream.write('  NO_MESH\n')
    stream.write('END_OUTPUT_&_POST_PROCESS\n')
    stream.write('$-------------------------------------------------------------------\n')

    stream.close()
    
