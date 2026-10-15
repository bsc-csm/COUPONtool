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
import numpy as np
import os

from utils.composites.create_misalignment import createMisalignement 
from COUPON_mesher.src.Readers.ReadAlyaMat import readAlyaMatDat
from COUPON_mesher.src.Readers.ReadAlyaGeo import readAlyaGeoDat
from COUPON_mesher.src.Readers.ReadAlyaFix import readAlyaFixBou
from COUPON_mesher.src.Writers.WriteAlyaMat import *
from COUPON_mesher.src.Writers.WriteAlyaFie import *
from COUPON_mesher.src.Writers.WriteAlyaCha import writeAlyaChaDat
from COUPON_mesher.src.Writers.WriteAlyaSet import *
from COUPON_mesher.src.Writers.WriteAlyaFix import *
from COUPON_mesher.src.Operations.reorientElements import reorient_hex08_radial
from COUPON_mesher.src.Operations.createGaps import create_gaps_as_a_new_material
from COUPON_mesher.src.Operations.zeroThickness import getListNodesUsingThresholdDirectionZ
from COUPON_mesher.src.Operations.zeroThickness import translationListOfNodesDirectionZ
from COUPON_mesher.src.Operations.zeroThickness import modifyAlyaCOORDINATESDirectionZ

VERBOSITY = 1

if VERBOSITY == 1:
    def verbosityPrint(str):
        print(str)
else:
    def verbosityPrint(str):
        pass

def from_array_to_dict(
        array):
    """
    Input    : array : A 2D-dimensional array
    Output   : A dictionary considering in which the key is the first item of the
               row array
    Example  : I = [[1,2,3],[4,5,6],[7,8,9]] -> O = {1 : [2,3], 4 : [5,6], 7 : [8,9]}
    """
    r = dict()
    for x in array:
        r[int(x[0])] = numpy.array(x[1:])
    return r

def add_interfaces(
        layup):
    """
    Insert 'i' between plies with different orientations.
    """
    if not layup:
        return []
    sq_coh = [layup[0]]
    for previous_angle, current_angle in zip(layup,layup[1:]):
        if previous_angle != current_angle:
            sq_coh.append('i')
        sq_coh.append(current_angle)
    return sq_coh

def get_gmsh_physical_volume_codes(
        layup_all,
        kfl_coh,
        nregi):
    """
    Get Gmsh Physical volume entity codes from Gmsh script.
    Gmsh order: [damage_layers, elastic_layers] e.g.
                [laydama1,intdama1,laydama2,intdama2 ... layelas1,int_elas1,layelas2,intelas2]
    
    """
    gmsh_codes_bulk_dama = []
    gmsh_codes_inte_dama = []
    gmsh_codes_bulk_elas = []
    gmsh_codes_inte_elas = []
    for i in range(len(layup_all)):
        iam = layup_all[i]
        if iam == 'i':
            gmsh_codes_inte_dama.append(i+1)
        else:
            gmsh_codes_bulk_dama.append(i+1)
    if nregi > 1:
        for i in range(len(layup_all)):
            iam = layup_all[i]
            if iam == 'i':
                gmsh_codes_inte_elas.append(len(layup_all)+i+1)
            else:
                gmsh_codes_bulk_elas.append(len(layup_all)+i+1)
    gmsh_code_mat_extra = len(layup_all)*nregi + 1
    gmsh_code_mat_extra2 = len(layup_all)*nregi + 2
    gmsh_codes = [gmsh_codes_bulk_dama,
                  gmsh_codes_inte_dama,
                  gmsh_codes_bulk_elas,
                  gmsh_codes_inte_elas,
                  gmsh_code_mat_extra, 
                  gmsh_code_mat_extra2]
    return gmsh_codes

def operateOnMesh(
        fileName,
        outputPath,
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
        T_COH):

    # Geometry
    try:
        geometry  = params_gen['Geometry']
    except:
        raise ValueError(f"Geometry not found!: {geometry}")

    # Reorient elements when necessary
    if geometry == 'pan-singly-curved':
        L = float(params_gen.get('Plate', {}).get('L', 1.0))
        R = float(params_gen.get('Plate', {}).get('R', 1.0))
        cz = -np.sqrt(R**2 - (L/2)**2)
        reorient_hex08_radial(
            input_file=os.path.join(outputPath,fileName+'.geo.dat'),
            output_file=os.path.join(outputPath,fileName+'.geo.dat'),
            center_z=cz
        )        
    
    # Get info Gmsh
    nelem, nmate_gmsh, mat_list_gmsh = readAlyaMatDat(
        os.path.join(outputPath,fileName+'.mat.dat')
    )

    # Presence of misalignment
    if kfl_mis:
        layup = createMisalignement(
            layup,
            misList
        )
    # Add cohesive elements
    if kfl_coh:
        layup_all = add_interfaces(layup)
    else:
        layup_all = layup
   
    # Get gmsh codes 
    gmsh_mat_codes = get_gmsh_physical_volume_codes(
        layup_all,
        kfl_coh,
        nregi
    )
    gmsh_codes_bulk_dama = gmsh_mat_codes[0]
    gmsh_codes_inte_dama = gmsh_mat_codes[1]
    gmsh_codes_bulk_elas = gmsh_mat_codes[2]
    gmsh_codes_inte_elas = gmsh_mat_codes[3]
    gmsh_code_mat_extra  = gmsh_mat_codes[4]
    gmsh_code_mat_extra2 = gmsh_mat_codes[5]
    
    # Write Alya mat and renumbering
    mat_list_alya = writeAlyaMatDat_renum1(
        os.path.join(outputPath,fileName+'.mat.dat'),
        layup,
        layup_all,
        mat_list_gmsh,
        gmsh_codes_bulk_dama,
        gmsh_codes_inte_dama,
        gmsh_codes_bulk_elas,
        gmsh_codes_inte_elas,
        gmsh_code_mat_extra,
        gmsh_code_mat_extra2,
    )
    nmate_alya = max(mat_list_alya)
    # Write alya fie based on layup sequence
    fie_list = writeAlyaFieDat(
        os.path.join(outputPath,fileName+'.fie.dat'),
        layup_all,
        mat_list_gmsh,
        nregi
    )
    # Write alya cha
    cha_list=[]
    if kfl_coh:
        cha_list = writeAlyaChaDat(
            os.path.join(outputPath,fileName+'.cha.dat'),
            mat_list_gmsh,
            gmsh_codes_inte_dama,
            gmsh_codes_inte_elas,
            gmsh_code_mat_extra2
        )
    # Presence of gaps
    # We modify mat_list_alya
    if kfl_gap:
        L     = float(params_gen.get('Plate', {}).get('L', 1.0))
        W     = float(params_gen.get('Plate', {}).get('W', 1.0))
        coo_list, ele_list, bou_list = readAlyaGeoDat(os.path.join(
            outputPath,fileName+'.geo.dat')
        )
        nDict = from_array_to_dict(coo_list)
        create_gaps_as_a_new_material(
            fileName,
            outputPath,
            layup, L, W, T_LAY, T_COH, gapList, nDict,
            coo_list, ele_list, mat_list_gmsh, fie_list,
            cha_list, kfl_coh, kfl_coh_midplane
        )
    # Write alya fix
    nboun, bou_list_gmsh = readAlyaFixBou(
        os.path.join(outputPath,fileName+'.fix.bou')
    )
    bou_list_alya = writeAlyaFixDat_renum1(
        os.path.join(outputPath,fileName+'.fix.dat'),
        bou_list_gmsh,
        nmate_gmsh
    )
    # Write alya set based on layup sequence
    node_list=[]
    writeAlyaSetDat(
        os.path.join(outputPath,fileName+'.set.dat'),
        mat_list_gmsh,
        gmsh_codes_bulk_dama,
        gmsh_codes_inte_dama,
        gmsh_codes_bulk_elas,
        gmsh_codes_inte_elas,
        node_list,
        bou_list_alya
    )
    verbosityPrint('Done!')
    return
