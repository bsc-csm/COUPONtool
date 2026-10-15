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
from COUPON_gen.src.Geometries.GmshGeometry import *

def geometry_selector(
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
        kfl_coh_midplane):
    """
    Gmsh Geometry selector
    """

    if geometry == 'dcb':
        if dim == 2:
            gmshScript = f'{path}/../..'+'/COUPON_gen/src/Geometries/GmshScripts/dcb-3d.geo'
        else:
            gmshScript = f'{path}/../..'+'/COUPON_gen/src/Geometries/GmshScripts/dcb-2d.geo'
        with open(inputFile, 'w') as fileName:
            writeInputsGeo_dcb(fileName, params_gen, T_COH)
            

    elif geometry == 'open-hole':
        gmshScript =  f'{path}/../..'+'/COUPON_gen/src/Geometries/GmshScripts/oho-3d.geo'
        with open(inputFile, 'w') as fileName:
            writeInputsGeo_oho(fileName, params_gen, T_LAY, T_COH, layup, layupCLU, kfl_coh, kfl_coh_midplane)
            
    elif geometry == 'open-hole-2dsymm':
        gmshScript =  f'{path}/../..'+'/COUPON_gen/src/Geometries/GmshScripts/oho-sym-2d.geo'
        with open(inputFile, 'w') as fileName:
            writeInputsGeo_oho(fileName, params_gen, T_LAY, T_COH, layup, layupCLU, kfl_coh, kfl_coh_midplane)
            
    elif geometry == 'open-hole-two-regions':
        gmshScript =  f'{path}/../..'+'/COUPON_gen/src/Geometries/GmshScripts/oho-2regions-3d.geo'
        with open(inputFile, 'w') as fileName:
            writeInputsGeo_oho(fileName, params_gen, T_LAY, T_COH, layup, layupCLU, kfl_coh, kfl_coh_midplane)
            
    elif geometry == 'open-hole-two-regions-symm':
        gmshScript =  f'{path}/../..'+'/COUPON_gen/src/Geometries/GmshScripts/oho-2regions-sym-3d.geo'
        with open(inputFile, 'w') as fileName:
            writeInputsGeo_oho(fileName, params_gen, T_LAY, T_COH, layup, layupCLU, kfl_coh, kfl_coh_midplane)
            
    elif geometry == 'pan-flat':
        gmshScript = f'{path}/../..'+'/COUPON_gen/src/Geometries/GmshScripts/pan-flat-3d.geo'
        with open(inputFile, 'w') as fileName:
            writeInputsGeo_pan(fileName, params_gen, T_LAY, layup, layupCLU)
            
    elif geometry == 'pan-singly-curved':
        gmshScript = f'{path}/../..'+'/COUPON_gen/src/Geometries/GmshScripts/pan-singly-curved-3d.geo'
        with open(inputFile, 'w') as fileName:
            writeInputsGeo_pan_singly_curved(fileName, params_gen, T_LAY, layup, layupCLU)
            
    elif geometry == 'pan-doubly-curved':
        gmshScript = f'{path}/../..'+'/COUPON_gen/src/Geometries/GmshScripts/pan-doubly-curved-3d.geo'
        with open(inputFile, 'w') as fileName:
            writeInputsGeo_pan_doubly_curved(fileName, params_gen, T_LAY, layup, layupCLU)
    
    else:
        raise ValueError(f"Unsupported geometry: {geometry}")

    return gmshScript
