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


def writeAlyaSld_DCB3d(file, filename, params_job, kfl_coh, freq, nmate,
                       totalTime, prescribedDisplacement,
                       le,
                       E11, E22, E33, NU12, NU13, NU23, G12, G13, G23,
                       YT, SL,
                       G_IC, G_IIC, NCE, etaBK, Kcoh, dcMax,
                       debug):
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
    stream.write('$    \\ \n')
    stream.write('$    _\\/ z\n')
    stream.write('$\n')
    stream.write('$   CODE 1: ENCASTRE FACE,  X= -L/2\n')
    stream.write('$   CODE 2: PRESCRIBED LOAD FACE, X= L/2\n')
    stream.write('$   CODE 3: PRESSURE FACE, Z= 0 and Z= T_LAM\n')
    stream.write('$\n')
    stream.write('$\n')
    stream.write('$ Materials:\n')
    stream.write('$    CODE   1: PLY-1\n')
    stream.write('$    CODE   2: PLY-2\n')
    stream.write('$     ...\n')
    stream.write('$    CODE N-1: COHESIVE\n')
    stream.write('$    CODE   N: GAP\n')
    stream.write('$\n')
    stream.write('$ Units:     SI (-)\n')
    stream.write('$\n')
    stream.write(f'$ Reference: {project_name:s} project\n')
    stream.write('$\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('PHYSICAL_PROBLEM\n')
    stream.write('  PROBLEM_DEFINITION\n')
    stream.write('    TEMPORAL_DERIVATIVES: STATIC\n')
    stream.write('    NLGEOM:               ON\n')
    stream.write('    THERMAL_ANALYSIS:     OFF\n')
    stream.write('  END_PROBLEM_DEFINITION\n')
    stream.write('  PROPERTIES\n')
    nmate_bulk = nmate
    if kfl_coh:
        nmate_bulk = nmate - 1
    for i in range(nmate_bulk):
        stream.write(f'    MATERIAL          = {i+1}\n')
        stream.write('    CONSTITUTIVE_MODEL: ORTHOTROPIC \\ \n')
        stream.write(f'      {E11:1.3f} {E22:1.3f} {E33:1.3f} {NU12:1.3f} {NU13:1.3f} {NU23:1.3f} {G12:1.3f} {G23:1.3f} {G23:1.3f}\n')
    if kfl_coh:
        YT_UD, SL_UD = YT, SL
        # Calculate interface strength based on engineering solution
        tauI, tauII  = interface_strengths_Turon2018_with_engineering_solution(E22, G12, YT_UD, SL_UD, G_IC, G_IIC, NCE, le)
        stream.write(f'    MATERIAL          = {nmate_bulk + 1}\n')
        stream.write('    COHESIVE_MODEL: TURON, CURRENT \\ \n')
        stream.write(f'      {G_IC:1.4f} {G_IIC:1.4f} {tauI:1.4f} {tauII:1.4f} {etaBK:1.4f} {Kcoh:1.1e} {0.0:1.4f} {0.0:1.4f} {dcMax:1.4f}\n')
    stream.write('  END_PROPERTIES\n')
    stream.write('  PARAMETERS\n')
    stream.write('    CSYS_MATERIAL: FIELD= 1, ORIENTATION, TYPE= ELEMENT_NORMAL, REFAXIS= 1\n')
    stream.write('  END_PARAMETERS\n')
    stream.write('END_PHYSICAL_PROBLEM\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('NUMERICAL_TREATMENT\n')
    stream.write('  TIME_TREATMENT:      IMPLICIT\n')
    stream.write('  TIME_INTEGRATION:    NEWMARK, DAMPED\n')
    stream.write('  STEADY_STATE:        OFF\n')
    stream.write('  ALGEBRAIC_SOLVER:\n')
    stream.write('$    SOLVER:            GMRES, KRYLOV= 100\n')
    stream.write('$    CONVERGENCE:       ITERATIONS= 1000, TOLERANCE= 1.0E-6\n')
    stream.write('$    PRECONDITIONER:    DIAGONAL, RIGHT\n')
    stream.write('$    RESIDUAL:          RHS\n')
    stream.write('$    OUTPUT:            CONVERGENCE\n')
    stream.write('    SOLVER:            DIRECT\n')
    stream.write('  END_ALGEBRAIC_SOLVER\n')
    stream.write('  RESIDUAL:            STANDARD\n')
    stream.write('  SAFETY_FACTOR=       1.0\n')
    stream.write('  CONVERGENCE_TOLER=   1.0E-4, 1.0E-3\n')
    stream.write('  MAXIMUM_ITERATIONS=  10\n')
    stream.write('  VECTORIZED_ASSEMBLY: ON\n') 
    stream.write('END_NUMERICAL_TREATMENT\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('OUTPUT_&_POST_PROCESS\n')
    if debug:
        stream.write('  START_POSTPROCESS_AT: STEP= 0\n')
        stream.write('  POSTPROCESS PARTI\n')
        stream.write('  POSTPROCESS PMATE\n')
        stream.write('  POSTPROCESS FIXNO\n')
        stream.write('  POSTPROCESS BOCOD\n')
        stream.write('  POSTPROCESS NPOIN\n')
        stream.write('  POSTPROCESS NELEM\n')
        stream.write('  POSTPROCESS BOSET\n')
        stream.write('  POSTPROCESS ELSET\n')
        stream.write('$  POSTPROCESS NOSET\n')
        stream.write('  POSTPROCESS CELEN\n')
        stream.write('  POSTPROCESS AXIS1\n')
        stream.write('  POSTPROCESS AXIS2\n')
        stream.write('  POSTPROCESS AXIS3\n')
        stream.write('  POSTPROCESS ORIEN\n')
        stream.write('  POSTPROCESS ELNOR\n')
        stream.write('  POSTPROCESS STACK\n')
        stream.write('  POSTPROCESS PELCH\n')
        stream.write('  POSTPROCESS PELTY\n')
        stream.write('  POSTPROCESS BVESS\n')
        stream.write('  POSTPROCESS DISPL\n')
        stream.write('  POSTPROCESS DCOHE\n')
    stream.write(f'  ELEMENT_SET, STEPS= {freq}\n')
    stream.write('    EDISD\n')
    stream.write('  END_ELEMENT_SET\n')
    stream.write('END_OUTPUT_&_POST_PROCESS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('BOUNDARY_CONDITIONS, TRANSIENT\n')
    stream.write('  CODES, NODES\n')
    stream.write('    1 & 2 111 0.0 0.0 0.0 \n')
    stream.write('    3 & 4 111 0.0 0.0 0.0, MODULE_FUNCTIONS= 1\n')
    stream.write('  END_CODES\n')
    stream.write('  FUNCTIONS\n')
    stream.write('    TOTAL_NUMBER= 1\n')
    stream.write('    CONDITION\n')
    stream.write('      FUNCTION_NUMBER=  1\n')
    stream.write('      TIME_SHAPE:       DISCRETE\n')
    stream.write('      SHAPE_DEFINITION: DISPLACEMENT\n')
    stream.write('        2\n')
    stream.write('        0.0         0.0  0.0      0.0\n')
    stream.write(f'        {totalTime:1.4e} 0.0 0.0 {prescribedDisplacement:1.4e}\n')
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_CONDITION\n')
    stream.write('  END_FUNCTIONS\n')
    stream.write('END_BOUNDARY_CONDITIONS\n')
    stream.write('$-------------------------------------------------------------------\n')
    
    stream.close()
    
    return
