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
from utils.composites.insitu_strengths import in_situ_strengths
from utils.composites.interf_strengths import interface_strengths_Turon2018_with_engineering_solution
from utils.composites.eta_BK import etaBK_value


def writeAlyaSld_OH(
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
    3-d Open-Hole
    Alya caseName.sld.dat file
    """
    
    # Get job parameters
    project_name = params_job['Project']

    # Get geometrical parameters
    L         = float(params_gen['Plate']['L'])
    W         = float(params_gen['Plate']['W'])
    R         = float(params_gen['Plate']['R'])
    T_LAY     = float(params_gen['Layup']['tply'])
    T_COH     = float(params_gen['Layup']['tcoh'])
    layup     = params_gen['Layup']['ori']
    # Presence of misalignment
    kfl_mis          = params_gen.get('Other', {}).get('kfl_mis', False)
    misList          = params_gen.get('Other', {}).get('misList', [[], ])
    if kfl_mis:
        layup = createMisalignement(
            layup,
            misList
        )
    layupLOC  = params_gen['Layup']['loc']
    layupCLU  = params_gen['Layup']['clu']
    d1MaxList = params_gen['Layup']['d1max']
    d2MaxList = params_gen['Layup']['d2max']
    d3MaxList = params_gen['Layup']['d3max']
    d4MaxList = params_gen['Layup']['d5max']
    d5MaxList = params_gen['Layup']['d5max']
    d6MaxList = params_gen['Layup']['d6max']
    dcMax     = params_gen['Layup']['dcmax'] 
    # Total plate thickness
    if kfl_coh_midplane:
        T = len(layup)*T_LAY + (len(layup) - 1)*T_COH 
    else:
        T = len(layup)*T_LAY + (len(layup) - 2)*T_COH
        
    # Get material parameters
    E11      = float(params_mat['Elastic']['E11'])
    E11C     = float(params_mat['Elastic']['E11c']) 
    E22      = float(params_mat['Elastic']['E22']) 
    E22C     = float(params_mat['Elastic']['E22c'])
    NU12     = float(params_mat['Elastic']['nu12'])
    NU23     = float(params_mat['Elastic']['nu23'])
    G12      = float(params_mat['Elastic']['G12'])
    XT       = float(params_mat['Strength']['XT'])
    XC       = float(params_mat['Strength']['XC'])
    YT       = float(params_mat['Strength']['YT'])
    YC       = float(params_mat['Strength']['YC'])
    SL       = float(params_mat['Strength']['SL'])
    YBT      = float(params_mat['Strength']['YBT']) 
    YBC      = float(params_mat['Strength']['YBC'])
    DENSITY  = float(params_mat['Other']['rho'])
    fxT      = float(params_mat['Other']['fxT']) 
    fxC      = float(params_mat['Other']['fxC'])
    fgT      = float(params_mat['Other']['fgT'])
    fgC      = float(params_mat['Other']['fgC'])
    ALPHA_O  = float(params_mat['Other']['ALPHA_O'])
    SPLAS    = float(params_mat['Other']['Splas'])
    KPLAS    = float(params_mat['Other']['Kplas'])
    muGSL    = float(params_mat['Other']['muGSL'])
    mufXC    = float(params_mat['Other']['mufXC'])
    GXT      = float(params_mat['Energies']['GXT'])
    GXC      = float(params_mat['Energies']['GXC'])
    GYT      = float(params_mat['Energies']['GYT'])
    GSL      = float(params_mat['Energies']['GSL'])
    try:
        GYC  = float(params_mat['Energies']['GYC'])
    except:
        GYC  = GSL/cos(ALPHA_O*pi/180.)
    ALPHA_11 = float(params_mat['Hygrothermal']['a11'])
    ALPHA_22 = float(params_mat['Hygrothermal']['a22'])
    BETA_11  = float(params_mat['Hygrothermal']['b11'])
    BETA_22  = float(params_mat['Hygrothermal']['b22'])
    rhocoh   = float(params_mat['Cohesive']['rhoc'])
    GIc      = float(params_mat['Cohesive']['GIc'])
    GIIc     = float(params_mat['Cohesive']['GIIc'])
    NCE      = int(params_mat['Cohesive']['nce'])
    etaBK    = float(params_mat['Cohesive']['etaBK'])  
    Kcoh     = float(params_mat['Cohesive']['Kp'])
    try:
        G25c = float(params_mat['Cohesive']['G25c'])
        G50c = float(params_mat['Cohesive']['G50c'])
        G75c = float(params_mat['Cohesive']['G75c'])
    except:
        G25c = -1
        G50c = -1
        G75c = -1
        
    # General mesh parameters
    le = float(params_msh['le'])
        
    # Get solver parameters
    debug  = bool(params_sol['debug'])
    nlgeom = bool(params_sol['nlgeom'])
    t0     = float(params_sol['t0'])
    tf     = float(params_sol['tf'])
    ux     = float(params_sol['ux'])
    freq   = int(params_sol['freq'])    
    ms     = float(params_sol['ms'])
    
    stream = open(file, 'w')

    stream.write('$-------------------------------------------------------------------\n')
    stream.write('$\n')
    stream.write(f'$ {filename:s}\n')
    stream.write('$\n')
    stream.write('$ Dimensions:\n')
    stream.write(f'$   W= {W:1.3f}\n')
    stream.write(f'$   L= {L:1.3f}\n')
    stream.write(f'$   T= {T:1.3f}\n')
    stream.write(f'$   D= {R*2.0:1.3f}\n')
    stream.write('$\n')
    stream.write('$ Layup:\n')
    stream.write(f'$   tply= {T_LAY:1.3f}\n')
    stream.write(f'$   sq= {layup}\n')
    stream.write(f'$   tcoh= {T_COH:1.3e}\n')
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
    stream.write('$ Open-hole setup:\n')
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
    
    YT_UD = YT
    SL_UD = SL
    YC_UD = YC
    imate = 0
    for i in range(len(layup)):
        imate += 1
        # Calculate insitus
        tclus = T_LAY*layupCLU[i]
        loc   = layupLOC[i]
        YT, YC, SL = in_situ_strengths(tclus, loc, E11, E22, NU12, G12, YT_UD, YC_UD, SL_UD, KPLAS, SPLAS, GSL, GIc, GIIc)
        # Max. damaged variable per ply
        d1Max = d1MaxList[i]
        d2Max = d2MaxList[i]
        d3Max = d3MaxList[i]
        d4Max = d4MaxList[i]
        d5Max = d5MaxList[i]
        d6Max = d6MaxList[i]
        stream.write(f'    MATERIAL          = {imate}\n')
        stream.write(f'    DENSITY           = {DENSITY:1.4e}\n' )
        stream.write('    CONSTITUTIVE_MODEL: MAIMI, COZAR \\ \n')
        stream.write(f'      {E11:1.3f} {E22:1.3f}     {NU12:1.3f}   {NU23:1.3f} {G12:1.3f} \\ \n')
        stream.write(f'        {XT:1.3f}    {fxT:1.3f}  {XC:1.3f}   {fxC:1.3f}   {YT:1.3f}    {YC:1.3f} {SL:1.3f} \\ \n')
        stream.write(f'           {ALPHA_O*pi/180.:1.3f} \\ \n')
        stream.write(f'         {GXT:1.3f}    {fgT:1.3f}    {GXC:1.3f}   {fgC:1.3f}    {GYT:1.3f}      {GYC:1.3f}  {GSL:1.3f} \\ \n')
        stream.write(f'          {SPLAS:1.3f}    {KPLAS:1.3f} \\ \n')
        stream.write(f'           {0.0:1.3f} \\ \n')
        stream.write(f'          {ALPHA_11:1.2e} {ALPHA_22:1.2e}  {0.0:1.3f}   {BETA_11:1.2e} {BETA_22:1.2e}   {0.0:1.3f} \\ \n')
        stream.write(f'           {d1Max:1.4f}    {d2Max:1.4f}     {d3Max:1.4f}   {d4Max:1.4f}    {d5Max:1.4f}      {d6Max:1.4f} \\ \n')
        stream.write(f'           {T_LAY:1.3f}    {muGSL:1.3f}    {YBT:1.3f} {YBC:1.3f}    {mufXC:1.3f} {E11C:1.3f} {E22C:1.3f}\n')
        
    if kfl_coh:
        imate += 1
        # Calculate interface strength based on engineering solution
        # tauI2006, tauII2006 = interface_strengths_Turon2006_with_engineering_solution(E22, G12, YT_UD, SL_UD, G_IC, G_IIC, NCE, le)
        # tauI2018, tauII2018 = interface_strengths_Turon2018_with_engineering_solution(E22, G12, YT_UD, SL_UD, G_IC, G_IIC, NCE, le)
        tauI2006, tauII2006 = YT_UD, YT_UD*sqrt(GIIc/GIc)
        tauI2018, tauII2018 = YT_UD, SL_UD
        # Calculate optimum etaBK
        if G25c > 0.0 and G50c > 0.0 and G75c > 0.0:
            etaBK = etaBK_value(GIc, GIIc, G25c, G50c, G75c)
        stream.write(f'    MATERIAL          = {imate}\n')
        stream.write(f'    DENSITY           = {rhocoh:1.4e} {Kcoh:1.1e}\n')
        stream.write('    COHESIVE_MODEL: TURON, CURRENT \\ \n')
        stream.write(f'      {GIc:1.4f} {GIIc:1.4f} {tauI2018:1.4f} {tauII2018:1.4f} {etaBK:1.4f} {Kcoh:1.1e} {0.0:1.4f} {0.0:1.4f} {dcMax:1.4f} {1.0:1.4f}\n')

    if nregi > 1:
        # Region without damage
        imate += 1
        stream.write(f'    MATERIAL          = {imate}\n')
        stream.write(f'    DENSITY           = {DENSITY:1.4e}\n')
        stream.write('    CONSTITUTIVE_MODEL: ORTHOTROPIC \\ \n')
        stream.write(f'      {E11:1.3f} {E22:1.3f} {E22:1.3f} {NU12:1.3f} {NU12:1.3f} {NU23:1.3f} {G12:1.3f} {G12:1.3f} {E22/2.0/(1+NU23):1.3f}\n')
        if kfl_coh:
            imate += 1
            stream.write(f'    MATERIAL          = {imate}\n')
            stream.write(f'    DENSITY           = {rhocoh:1.4e} {Kcoh:1.1e}\n')
            stream.write('    COHESIVE_MODEL: TURON, CURRENT \\ \n')
            stream.write(f'      {GIc:1.4f} {GIIc:1.4f} {tauI:1.4f} {tauII:1.4f} {etaBK:1.4f} {Kcoh:1.1e} {0.0:1.4f} {0.0:1.4f} {0.0001:1.4f}\n')
    
    if kfl_gap:
        imate += 1
        stream.write(f'    MATERIAL          = {imate}\n')
        stream.write(f'    DENSITY           = {DENSITY:1.4e}\n' )
        stream.write('    CONSTITUTIVE_MODEL: MAIMI, COZAR \\ \n')
        stream.write(f'      {E11:1.3f} {E22:1.3f}     {NU12:1.3f}   {NU23:1.3f} {G12:1.3f} \\ \n')
        stream.write(f'        {XT:1.3f}    {fxT:1.3f}  {XC:1.3f}   {fxC:1.3f}   {YT:1.3f}    {YC:1.3f} {SL:1.3f} \\ \n')
        stream.write(f'           {ALPHA_O*pi/180.:1.3f} \\ \n')
        stream.write(f'         {GXT:1.3f}    {fgT:1.3f}    {GXC:1.3f}   {fgC:1.3f}    {GYT:1.3f}      {GYC:1.3f}  {GSL:1.3f} \\ \n')
        stream.write(f'          {SPLAS:1.3f}    {KPLAS:1.3f} \\ \n')
        stream.write(f'           {0.0:1.3f} \\ \n')
        stream.write(f'          {ALPHA_11:1.2e} {ALPHA_22:1.2e}  {0.0:1.3f}   {BETA_11:1.2e} {BETA_22:1.2e}   {0.0:1.3f} \\ \n')
        stream.write(f'           {d1Max:1.4f}    {d2Max:1.4f}     {d3Max:1.4f}   {d4Max:1.4f}    {d5Max:1.4f}      {d6Max:1.4f} \\ \n')
        stream.write(f'           {T_LAY:1.3f}    {muGSL:1.3f}    {YBT:1.3f} {YBC:1.3f}    {mufXC:1.3f} {E11C:1.3f} {E22C:1.3f}\n')
        
    stream.write('  END_PROPERTIES\n')
    stream.write('  PARAMETERS\n')
    stream.write('    CSYS_MATERIAL: FIELD= 1, ORIENTATION, TYPE= GLOBAL, ROTAXIS= 3, REFAXIS= 1\n')
    stream.write('  END_PARAMETERS\n')
    stream.write('END_PHYSICAL_PROBLEM\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('NUMERICAL_TREATMENT\n')
    stream.write('  TIME_TREATMENT:      EXPLICIT\n')
    stream.write('  TIME_INTEGRATION:    TCHAMWA_WIELGOSZ, PHITW= 1.033\n')
    stream.write('  STEADY_STATE:        OFF\n')
    stream.write(f'  MASS_SCALING=        {ms:1.1e}\n')
    stream.write('  SAFETY_FACTOR=       0.9\n') 
    stream.write('  TIME_STEP_STRATEGY:  MIN_LENGTH, REFERENCE\n') 
    stream.write('  DTCRI_MIN=           5.0E-9\n') 
    stream.write('  ELEMENT_LENGTH:      VOLUME\n')
    stream.write('  DELETE_ELEMENT:      OFF\n')
    stream.write(f'  POSTPROCESS:         STEPS= {freq}\n')
    stream.write('  LOCKING_TREATMENT:   ON\n')
    stream.write('    METHOD:            JOLDES, KAPPA= 0.0833\n')
    stream.write('  END_LOCKING_TREATMENT\n')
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
        stream.write('  POSTPROCESS PELCH\n')
        stream.write('  POSTPROCESS PELTY\n')
        stream.write('  POSTPROCESS SRPRO\n')
        stream.write('  POSTPROCESS BVESS\n')
        stream.write('  POSTPROCESS DISPL\n')
        stream.write('  POSTPROCESS DAMAG\n')
        stream.write('  POSTPROCESS DCOHE\n')
    stream.write(f'  ELEMENT_SET, STEPS= {freq}\n')
    stream.write('    EDIS1\n')
    stream.write('    EDIS2\n')
    stream.write('    EDIS6\n')
    stream.write('    EDISD\n')
    stream.write('  END_ELEMENT_SET\n')
    stream.write(f'  BOUNDARY_SET, STEPS= {freq}\n')
    stream.write('    EPSXX\n')
    stream.write('    SIGXX\n')
    stream.write('  END_BOUNDARY_SET\n')
    stream.write(f'  REACTION_SET, NUMBER= 1, STEPS= {freq}, FORCE_DROP_PERCENTAGE= 30.0, TOLERANCE=0.0, COMPONENT= 1, ON_REACTION_SET= 1\n')
    stream.write(f'    REACTION_SET= 1, PLANE: AXIS= 1, GREATER_THAN= {L/2.-le/2.:1.3f}\n')
    stream.write('  END_REACTION_SET\n')
    stream.write('  QUANTITIES_OF_INTEREST\n')
    stream.write('    PROBLEM: OH\n')
    stream.write('  END_QUANTITIES_OF_INTEREST\n')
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
