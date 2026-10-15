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
from COUPON_mesher.src.GmshScripts.GmshMesh import writeInputsMesh
from COUPON_mesher.src.Mesher2D.Mesher2D import mesher2D
from COUPON_mesher.src.Mesher3D.Mesher3D import mesher3D
from COUPON_mesher.src.Operations.operations import operateOnMesh

VERBOSITY = 1

if VERBOSITY == 1:
    def verbosityPrint(str):
        print(str)
else:
    def verbosityPrint(str):
        pass

    
def COUPON_msh_start(
        JobName,
        gen_output,
        msh_output,
        params_gen,
        params_msh):
    """
    COUPON mesh start
    """
    
    # Get inputs
    nregi            = int(params_gen.get('Other', {}).get('Regions', 1))
    T_LAY            = params_gen.get('Layup', {}).get('tply', 0.)
    T_COH            = float(params_gen.get('Layup', {}).get('tcoh', 1.e-4))
    kfl_coh          = params_gen.get('Other', {}).get('kfl_coh', False)
    kfl_coh_midplane = params_gen.get('Other', {}).get('kfl_coh_midplane', False)
    layup            = params_gen.get('Layup', {}).get('ori', [])
    kfl_gap          = params_gen.get('Other', {}).get('kfl_gap', False)
    kfl_mis          = params_gen.get('Other', {}).get('kfl_mis', False)   
    gapList          = params_gen.get('Other', {}).get('gapList', [[], ])
    misList          = params_gen.get('Other', {}).get('misList', [[], ])
    kfl_mate         = str(params_gen.get('Other', {}).get('kfl_mate', 'isotropic'))
    dim              = int(params_gen.get('Other', {}).get('dim', 3))
    
    leGlob           = float(params_msh.get('leGlob', 1.0))
    le               = float(params_msh.get('le', 1.0))
    ne               = int(params_msh.get('ne', 1))
    eltyp            = str(params_msh.get('eltyp', 'hex08'))
    order            = int(params_msh.get('order', 1))
    kfl_zerothickness = params_msh.get('kfl_zerothickness', False)
    
    # Set paths for binaries
    gmshBinFile = params_msh['gmshBinFile_path']
    gmsh2alya   = params_msh['gmsh2alya_path']
    
    # Prepare Gmsh script
    inputFile = f'{gen_output}/inputs_msh.txt'
    fileName = open(inputFile, 'w')
    writeInputsMesh(fileName, eltyp, order, leGlob, le, ne)
    fileName.close()
    
    # Run mesher
    verbosityPrint('Running Gmsh...')
    if dim == 2:
        mesher2D(JobName, gmshBinFile, gmsh2alya, gen_output, msh_output)
    else:    
        mesher3D(JobName, gmshBinFile, gmsh2alya, gen_output, msh_output)
    
    # Run operations after mesher
    verbosityPrint('Operating on Alya mesh files...')
    operateOnMesh(
        JobName,
        msh_output,
        kfl_coh,
        kfl_coh_midplane,
        kfl_zerothickness,
        layup,
        kfl_gap,
        kfl_mis,
        nregi,
        params_gen,
        gapList,
        misList,
        T_LAY,
        T_COH
    )
