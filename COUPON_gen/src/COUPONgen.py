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
import os
import pathlib
import sys
import time

from utils.composites.create_misalignment import createMisalignement 
from COUPON_gen.src.Operations.operations import copy_file
from COUPON_gen.src.Geometries.geometry_selector import geometry_selector

VERBOSITY = 1

if VERBOSITY == 1:
    def verbosityPrint(str):
        print(str)
else:
    def verbosityPrint(str):
        pass

def COUPON_gen_start(JobName, gen_output, params_gen):

    # Get the start time
    st = time.time()

    # Get path
    path = pathlib.Path(__file__).parent.resolve()
    sys.path.append(path)
    
    # Geometry
    try:
        geometry  = params_gen['Geometry']
    except:
        raise ValueError(f"Geometry not found!: {geometry}")
    
    # Dimension
    try:
        dim = int(params_gen['Dimension'])
    except:
        raise ValueError(f"Space dimension not defined!: {geometry}")
    
    # Get inputs
    kfl_mate         = params_gen.get('Other', {}).get('kfl_mate', 'isotropic')
    kfl_coh          = params_gen.get('Other', {}).get('kfl_coh', False)
    kfl_mis          = params_gen.get('Other', {}).get('kfl_mis', False)
    misList          = params_gen.get('Other', {}).get('misList', [[], ])
    kfl_coh_midplane = params_gen.get('Other', {}).get('kfl_coh_midplane', False)
    layup            = params_gen.get('Layup', {}).get('ori', [])
    # Presence of misalignment
    if kfl_mis:
        layup = createMisalignement(
            layup,
            misList
        )
    layupCLU         = params_gen.get('Layup', {}).get('clu', [])
    T_LAY            = params_gen.get('Layup', {}).get('tply', 0.)
    T_COH            = params_gen.get('Layup', {}).get('tcoh', 1.e-4)
    
    # Geometry selector
    inputFile = f'{gen_output}/inputs_geo.txt'    
    gmshScript = geometry_selector(
        path,
        inputFile,
        geometry,
        dim,
        params_gen,
        T_LAY,
        T_COH,
        layup,
        layupCLU,
        kfl_coh,
        kfl_coh_midplane
    )
    # Prepare Gmsh .geo script
    verbosityPrint('Copying Gmsh script...')
    copy_file(
        gmshScript,
        gen_output+'/'+JobName+'.geo'
    )
    # Get the end time
    et = time.time()

    # Get the execution time
    elapsed_time = et - st
    
    if VERBOSITY == 1:
        print('Execution time:', round(elapsed_time,2), 'seconds')
