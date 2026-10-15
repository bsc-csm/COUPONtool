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
from math import pi, cos, sqrt

from utils.composites.create_misalignment import createMisalignement 

def writeAlyaSld_PAN(
        file,
        filename,
        params_job,
        params_gen,
        params_mat,
        params_msh,
        params_sol,
        kfl_coh,
        kfl_coh_midplane,
        kfl_gap,
        nregi):
    """
    3-d Panel
    Alya caseName.sld.dat file
    """
    
    # Get job parameters
    project_name = params_job['Project']

    # Get geometrical parameters
    try:
        L         = float(params_gen['Plate']['L'])
    except:
        pass
    try:
        W         = float(params_gen['Plate']['W'])
    except:
        pass
    T_LAY     = float(params_gen['Layup']['tply'])
    T_COH     = float(params_gen['Layup']['tcoh'])
    layup     = params_gen['Layup']['ori']
    # Total plate thickness
    if kfl_coh_midplane:
        T = len(layup)*T_LAY + (len(layup) - 1)*T_COH 
    else:
        T = len(layup)*T_LAY + (len(layup) - 2)*T_COH
    # Presence of misalignment
    kfl_mis          = params_gen.get('Other', {}).get('kfl_mis', False)
    misList          = params_gen.get('Other', {}).get('misList', [[], ])
    if kfl_mis:
        layup = createMisalignement(
            layup,
            misList
        )
        
    # Get material parameters
    E11      = float(params_mat['Elastic']['E11'])
    
    E22      = float(params_mat['Elastic']['E22']) 
   
    NU12     = float(params_mat['Elastic']['nu12'])
    NU23     = float(params_mat['Elastic']['nu23'])
    G12      = float(params_mat['Elastic']['G12'])
    DENSITY  = float(params_mat['Other']['rho'])
    ALPHA_11 = float(params_mat['Hygrothermal']['a11'])
    ALPHA_22 = float(params_mat['Hygrothermal']['a22'])
    BETA_11  = float(params_mat['Hygrothermal']['b11'])
    BETA_22  = float(params_mat['Hygrothermal']['b22'])
        
    # General mesh parameters
    le = float(params_msh['le'])
        
    # Get solver parameters
    debug  = bool(params_sol['debug'])
    nlgeom = bool(params_sol['nlgeom'])
    t0     = float(params_sol['t0'])
    tf     = float(params_sol['tf'])
    ux     = float(params_sol['ux']) 
    ms     = float(params_sol['ms'])
    
    stream = open(file, 'w')

    stream.write('$-------------------------------------------------------------------\n')
    stream.write('$\n')
    stream.write(f'$ {filename:s}\n')
    stream.write('$\n')
    stream.write('$ Dimensions:\n')
    try:
        stream.write(f'$   W= {W:1.3f}\n')
    except:
        pass
    try:
        stream.write(f'$   L= {L:1.3f}\n')
    except:
        pass
    stream.write('$\n')
    stream.write('$ Layup:\n')
    stream.write(f'$   tply= {T_LAY:1.3f}\n')
    stream.write(f'$   sq= {layup}\n')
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
    stream.write('$\n')
    stream.write('$ Panel setup:\n')
    stream.write('$          Step-1:\n')
    stream.write(f'$             Time interval: {t0:1.4e} to {tf:1.4e}\n')
    stream.write(f'$             Prescribed displacement: {ux:1.4f}\n')
    stream.write('$\n')
    stream.write('$ Mesh:\n')
    stream.write(f'$   le= {le:1.3f}\n')
    stream.write('$\n')
    stream.write('$ Materials:\n')
    stream.write('$   CODE   1: PLY-1\n')
    stream.write('$   CODE   2: PLY-2\n')
    stream.write('$   ...\n')
    if kfl_coh:
        stream.write('$   CODE N-1: COHESIVE\n')
    if kfl_gap:
        stream.write('$   CODE   N: GAP\n')
    stream.write('$\n')
    stream.write('$ Units:     SI (mm)\n')
    stream.write('$\n')
    stream.write(f'$ Reference: {project_name:s} project\n')
    stream.write('$\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('PHYSICAL_PROBLEM\n')
    stream.write('  PROBLEM_DEFINITION\n')
    stream.write('    TEMPORAL_DERIVATIVES: DYNAMIC\n')
    if nlgeom == True:
        stream.write('    NLGEOM:               ON\n')
    else:
        stream.write('    NLGEOM:               OFF\n')
    stream.write('    THERMAL_ANALYSIS:     OFF\n')
    stream.write('  END_PROBLEM_DEFINITION\n')
    stream.write('  PROPERTIES\n')
    
    imate = 0
    for i in range(len(layup)):
        imate += 1
        stream.write(f'    MATERIAL          = {imate}\n')
        stream.write(f'    DENSITY           = {DENSITY:1.4e}\n' )
        stream.write('    CONSTITUTIVE_MODEL: ORTHOTROPIC \\ \n')
        stream.write(f'      {E11:1.3f} {E22:1.3f} {E22:1.3f} {NU12:1.3f} {NU12:1.3f} {NU23:1.3f} {G12:1.3f} {G12:1.3f} {E22/2.0/(1+NU23):1.3f}\n')
    
    if kfl_gap:
        imate += 1
        stream.write(f'    MATERIAL          = {imate}\n')
        stream.write(f'    DENSITY           = {DENSITY:1.4e}\n' )
        stream.write('    CONSTITUTIVE_MODEL: ORTHOTROPIC \\ \n')
        stream.write(f'      {E11:1.3f} {E22:1.3f} {E22:1.3f} {NU12:1.3f} {NU12:1.3f} {NU23:1.3f} {G12:1.3f} {G12:1.3f} {E22/2.0/(1+NU23):1.3f}\n')
        
    stream.write('  END_PROPERTIES\n')
    stream.write('  PARAMETERS\n')
    stream.write('    CSYS_MATERIAL: FIELD= 1, ORIENTATION, TYPE= ELEMENT_NORMAL, REFAXIS= 2\n')
    stream.write('  END_PARAMETERS\n')
    stream.write('END_PHYSICAL_PROBLEM\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('NUMERICAL_TREATMENT\n')
    stream.write('  TIME_TREATMENT:      EXPLICIT\n')
    stream.write('  TIME_INTEGRATION:    TCHAMWA_WIELGOSZ, PHITW= 1.033\n')
    stream.write('  STEADY_STATE:        OFF\n')
    stream.write('  SAFETY_FACTOR=       0.9\n') 
    stream.write('  TIME_STEP_STRATEGY:  MIN_LENGTH, REFERENCE\n') 
    stream.write('  DTCRI_MIN=           5.0E-9\n') 
    stream.write('  ELEMENT_LENGTH:      VOLUME\n')
    stream.write('  DELETE_ELEMENT:      OFF\n')
    stream.write('  VECTORIZED_ASSEMBLY: ON\n') 
    stream.write('END_NUMERICAL_TREATMENT\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('OUTPUT_&_POST_PROCESS\n')
    stream.write('  START_POSTPROCESS_AT: STEP= 0\n')
    if debug:
        stream.write('  POSTPROCESS PARTI\n')
        stream.write('  POSTPROCESS PMATE\n')
        stream.write('  POSTPROCESS FIXNO\n')
        stream.write('  POSTPROCESS BOCOD\n')
        stream.write('  POSTPROCESS NPOIN\n')
        stream.write('  POSTPROCESS NELEM\n')
        stream.write('  POSTPROCESS BOSET\n')
        stream.write('  POSTPROCESS ELSET\n')
        stream.write('  POSTPROCESS CELEN\n')
        stream.write('  POSTPROCESS AXIS1\n')
        stream.write('  POSTPROCESS AXIS2\n')
        stream.write('  POSTPROCESS AXIS3\n')
        stream.write('  POSTPROCESS ORIEN\n')
        stream.write('  POSTPROCESS ELNOR\n')
        stream.write('  POSTPROCESS STACK\n')
        stream.write('  POSTPROCESS BVESS\n')
        stream.write('  POSTPROCESS DISPL\n')
    stream.write('END_OUTPUT_&_POST_PROCESS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('BOUNDARY_CONDITIONS, TRANSIENT\n')
    if kfl_gap:
        stream.write('  PARAMETERS\n')
        stream.write('    INITIAL_CONDITIONS: STATE, FIELD= 2\n')
        stream.write('  END_PARAMETERS\n')
    stream.write('  CODES, NODES\n')
    stream.write('    1     111 0.0 0.0 0.0 \n')
    stream.write('    2     111 1.0 0.0 0.0, DISCRETE_FUNCTIONS= DISPL\n')
    stream.write('  END_CODES\n')
    stream.write('END_BOUNDARY_CONDITIONS\n')
    stream.write('$-------------------------------------------------------------------\n')
    
    stream.close()
    
    return
