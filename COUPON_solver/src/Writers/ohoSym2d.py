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

from utils.composites.insitu_strengths import in_situ_strengths
from utils.composites.interf_strengths import interface_strengths_Turon2018_with_engineering_solution
from utils.composites.eta_BK import etaBK_value


def writeAlyaSld_oh2dsymm(file, filename, kfl_timei, params_job, freq, nmate,
                         t0, t1, tf, pressure, H, L, a, E, NU, debug):
    """ Alya caseName.sld.dat file
    """

    project_name = str(params_job['Project'])
    
    stream = open(file, 'w')

    stream.write('$-------------------------------------------------------------------\n')
    stream.write('$\n')
    stream.write(f'$ {filename:s}\n')
    stream.write('$\n')
    stream.write('$ Dimensions:\n')
    stream.write('$\n')
    stream.write('$ Boundary conditions:\n')
    stream.write('$\n')
    stream.write('$   ^ y\n')
    stream.write('$   |\n')
    stream.write('$   |      x\n')
    stream.write('$   o----->\n')
    stream.write('$\n')
    stream.write(f'$   CODE 1: TOP (Y={H:1.4f})\n')
    stream.write(f'$   CODE 2: HOLE (a={a:1.4f})\n')
    stream.write(f'$   CODE 3: LEFT (X={0})\n')
    stream.write(f'$   CODE 4: RIGHT (X={L:1.4f})\n')
    stream.write(f'$   CODE 5: BOTTOM (Y={0})\n')
    stream.write('$\n')
    stream.write('$\n')
    stream.write('$ Materials:\n')
    stream.write('$    CODE   1: MATER\n')
    stream.write('$\n')
    stream.write('$ Units:     SI (mm)\n')
    stream.write('$\n')
    stream.write(f'$ Reference: {project_name:s} project\n')
    stream.write('$\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('PHYSICAL_PROBLEM\n')
    stream.write('  PROBLEM_DEFINITION\n')
    stream.write('    TEMPORAL_DERIVATIVES: STATIC\n')
    stream.write('    PLANE:                STRESS\n')
    stream.write('    THICKNESS_OUT_OF_PLANE= 1.0\n')
    stream.write('    NLGEOM:               OFF\n')
    stream.write('  END_PROBLEM_DEFINITION\n')
    stream.write('  PROPERTIES\n')
    stream.write(f'    MATERIAL          = {nmate}\n')
    stream.write('    CONSTITUTIVE_MODEL: ISOTROPIC \\ \n')
    stream.write(f'      {E:1.3f} {NU:1.3f}\n')
    stream.write('  END_PROPERTIES\n')
    stream.write('END_PHYSICAL_PROBLEM\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('NUMERICAL_TREATMENT\n')
    stream.write('  TIME_TREATMENT:      IMPLICIT\n')
    stream.write('  TIME_INTEGRATION:    NEWMARK\n')
    stream.write('  STEADY_STATE:        OFF\n')
    stream.write('  ALGEBRAIC_SOLVER:\n')
   #stream.write('    SOLVER:            DIRECT\n')
    stream.write('    SOLVER:            CG\n')
    stream.write('    CONVERGENCE:       ITERATIONS= 2000, TOLERANCE= 1.0E-11\n')
    stream.write('    PRECONDITIONER:    DIAGONAL\n')
    stream.write('    RESIDUAL:          RHS\n')
    stream.write('    OPTIONS:           ZERO_FIXITY\n')
    if debug:
        stream.write('    OUTPUT:            CONVERGENCE\n')
    stream.write('  END_ALGEBRAIC_SOLVER\n')
    stream.write('  RESIDUAL:            STANDARD\n')
    stream.write('  SAFETY_FACTOR=       1.0\n')
    stream.write('  CONVERGENCE_TOLER=   1.0E-6, 1.0E-6\n')
    stream.write('  MAXIMUM_ITERATIONS=  1\n')
    stream.write('  VECTORIZED_ASSEMBLY: ON\n')
    stream.write('END_NUMERICAL_TREATMENT\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('OUTPUT_&_POST_PROCESS\n')
    stream.write('  START_POSTPROCESS_AT: STEP= 0\n')
    if debug:
        stream.write('  POSTPROCESS PARTI\n')
        stream.write('  POSTPROCESS PMATE\n')
        stream.write('  POSTPROCESS FIXNO\n')
        stream.write('  POSTPROCESS FIXBO\n')
        stream.write('  POSTPROCESS BOCOD\n')
        stream.write('  POSTPROCESS NPOIN\n')
        stream.write('  POSTPROCESS NELEM\n')
        stream.write('$  POSTPROCESS NOSET\n')
        stream.write('  POSTPROCESS CELEN\n')
        stream.write('  POSTPROCESS FEXTE\n')
        stream.write('  POSTPROCESS PRESS\n')
        stream.write('  POSTPROCESS ORIEN\n')
        stream.write('  POSTPROCESS STACK\n')
        stream.write('  POSTPROCESS DISPL\n')
    stream.write(f'  NODE_SET, STEPS= {freq}\n')
    stream.write('    SIGXX\n')
    stream.write('    SIGYY\n')
    stream.write('  END_NODE_SET\n')
    stream.write(f'  BOUNDARY_SET, STEPS= {freq}\n')
    stream.write('    FOBOX\n')
    stream.write('    FOBOY\n')
    stream.write('    FOBOU\n')
    stream.write('    TRNOR\n')
    stream.write('  END_BOUNDARY_SET\n')
    stream.write('END_OUTPUT_&_POST_PROCESS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('BOUNDARY_CONDITIONS, TRANSIENT\n')
    stream.write('  CODES, NODES\n')
    stream.write('        5 01 0.0 0.0\n')
    stream.write('    2 & 5 01 0.0 0.0\n')
    stream.write('    4 & 5 01 0.0 0.0\n')
    stream.write('        3 10 0.0 0.0\n')
    stream.write('    1 & 3 10 0.0 0.0\n')
    stream.write('    2 & 3 10 0.0 0.0\n')
    stream.write('  END_CODES\n')
    stream.write('  CODES, BOUNDARIES\n')
    stream.write('        1  6 0.0 1.0, DISCRETE_FUNCTIONS= TRACT\n')
    stream.write('  END_CODES\n')
    stream.write('END_BOUNDARY_CONDITIONS\n')
    stream.write('$-------------------------------------------------------------------\n')
    
    stream.close()
    
    return
