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

def add_interfaces(layup):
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

def writeInputGeoLayup(
        inputFile,
        kfl_coh,
        layup,
        layupCLU,
        tply,
        tcoh):
    """
    Write .geo inputs related to layup 
    """
    
    # Layup
    if kfl_coh:
        layup_all = add_interfaces(layup)
        inputFile.write('cohesive = 1;\n')
    else:
        layup_all = layup
        inputFile.write('cohesive = 0;\n')
    inputFile.write(f'nlay = {len(layup_all)};\n')
    
    inputFile.write('sq ='+' {')
    for i in range(len(layup_all)):
        ivalue = layup_all[i]
        if ivalue == 'i':
            inputFile.write('0')
        else:
            inputFile.write(f'{layup_all[i]}')
        if i == len(layup_all)-1:
            inputFile.write('};\n')
        else:
            inputFile.write(',')

    inputFile.write('tp ='+' {')
    for i in range(len(layup_all)):
        ivalue = layup_all[i]
        if ivalue == 'i':
            inputFile.write('tcoh')
        else:
            inputFile.write('tply')
        if i == len(layup_all)-1:
            inputFile.write('};\n')
        else:
            inputFile.write(',')

    if kfl_coh:
        inputFile.write('coh ='+' {')
        for i in range(len(layup_all)):
            ivalue = layup_all[i]
            if ivalue == 'i':
                inputFile.write('1')
            else:
                inputFile.write('0')
            if i == len(layup_all)-1:
                inputFile.write('};\n')
            else:
                inputFile.write(f',')

    return


def writeInputsGeo_dcb(
        inputFile,
        params,
        tcoh):
    """
    DCB specimen
    Standard:
    """

    # Get dimensions
    W = params['Plate']['W']
    L = params['Plate']['L']
    T = params['Plate']['T']
    a0 = params['Plate']['a0']
    
    # Geometry 
    inputFile.write(f'W = {W};\n')
    inputFile.write(f'L = {L};\n')
    inputFile.write(f'T = {T};\n')
    inputFile.write(f'a0 = {a0};\n')
    inputFile.write(f'tcoh = {tcoh};\n')

    
def writeInputsGeo_oho(
        inputFile,
        params,
        tply,
        tcoh,
        layup,
        layupCLU,
        kfl_coh,
        kfl_coh_midplane):
    """
    Open-Hole specimen
    Standard: 
    """

    # Get dimensions
    dim = int(params['Dimension'])
    if dim == 2:
        # Get dimensions
        H = params['Plate']['H']
        L = params['Plate']['L']
        a = params['Plate']['a'] 
    else:
        W = params['Plate']['W']
        L = params['Plate']['L']
        R = params['Plate']['R']
        try:
            a = params['Plate']['a']
        except:
            a = 0.0    
            # Geometry 
            inputFile.write(f'W = {W};\n')
            inputFile.write(f'L = {L};\n')
            inputFile.write(f'R = {R};\n')
            inputFile.write(f'a = {a};\n')
        # Layup
        inputFile.write(f'tply = {tply};\n')
        inputFile.write(f'tcoh = {tcoh};\n')
        writeInputGeoLayup(inputFile, kfl_coh, layup, layupCLU, tply, tcoh)



def writeInputsGeo_unn(
        inputFile,
        params,
        tply,
        layup,
        layupCLU):
    """
    Unnotched specimen
    Standard:
    """
    # Get dimensions
    W = params['Plate']['W']
    L = params['Plate']['L']

    # Geometry 
    inputFile.write(f'W = {W};\n')
    inputFile.write(f'L = {L};\n')
    inputFile.write(f'tply = {tply};\n')
    
    # Layup
    nply = len(layup)
    inputFile.write(f'nlay = {nply};\n')
    inputFile.write('sq ='+' {')
    for i in range(len(layup)):
        if i != len(layup)-1:
            inputFile.write(f'{layup[i]},')
        else:
            inputFile.write(f'{layup[i]}'+'};\n')
    inputFile.write('tp ='+' {')
    for i in range(len(layup)):
        tclu = layupCLU[i]
        if i != len(layup)-1:
            inputFile.write('tply,')
        else:
            inputFile.write('tply'+'};\n')
            
    return

def writeInputsGeo_pan(
        inputFile,
        params,
        tply,
        layup,
        layupCLU):
    """
    Flat-panel
    Standard:
    """
    # Get dimensions
    W = params['Plate']['W']
    L = params['Plate']['L']

    # Geometry 
    inputFile.write(f'W = {W};\n')
    inputFile.write(f'L = {L};\n')
    inputFile.write(f'tply = {tply};\n')
    inputFile.write(f'tcoh = {0.0};\n') # harcoded
    
    # Layup
    nply = len(layup)
    inputFile.write(f'nlay = {nply};\n')
    inputFile.write('sq ='+' {')
    for i in range(len(layup)):
        if i != len(layup)-1:
            inputFile.write(f'{layup[i]},')
        else:
            inputFile.write(f'{layup[i]}'+'};\n')
    inputFile.write('tp ='+' {')
    for i in range(len(layup)):
        tclu = layupCLU[i]
        if i != len(layup)-1:
            inputFile.write('tply,')
        else:
            inputFile.write('tply'+'};\n')

    # harcoded
    inputFile.write('coh ='+' {')
    for i in range(len(layup)):
        inputFile.write('0')
        if i == len(layup)-1:
            inputFile.write('};\n')
        else:
            inputFile.write(f',')
            
    return


def writeInputsGeo_pan_singly_curved(
        inputFile,
        params,
        tply,
        layup,
        layupCLU):
    """
    Singly-curved-panel
    Standard:
    """
    # Get dimensions
    W = params['Plate']['W']
    L = params['Plate']['L']
    R = params['Plate']['R']

    # Geometry 
    inputFile.write(f'W = {W};\n')
    inputFile.write(f'L = {L};\n')
    inputFile.write(f'R = {R};\n')
    inputFile.write(f'tply = {tply};\n')
    inputFile.write(f'tcoh = {0.0};\n') # harcoded
    
    # Layup
    nply = len(layup)
    inputFile.write(f'nlay = {nply};\n')
    inputFile.write('sq ='+' {')
    for i in range(len(layup)):
        if i != len(layup)-1:
            inputFile.write(f'{layup[i]},')
        else:
            inputFile.write(f'{layup[i]}'+'};\n')
    inputFile.write('tp ='+' {')
    for i in range(len(layup)):
        tclu = layupCLU[i]
        if i != len(layup)-1:
            inputFile.write('tply,')
        else:
            inputFile.write('tply'+'};\n')

    # harcoded
    inputFile.write('coh ='+' {')
    for i in range(len(layup)):
        inputFile.write('0')
        if i == len(layup)-1:
            inputFile.write('};\n')
        else:
            inputFile.write(f',')
            
    return

def writeInputsGeo_pan_doubly_curved(
        inputFile,
        params,
        tply,
        layup,
        layupCLU):
    """
    Doubly-curved panel
    Standard:
    """
    # Get dimensions
    D = params['Plate']['D']
    f = params['Plate']['f']

    # Geometry 
    inputFile.write(f'D = {D};\n')
    inputFile.write(f'f = {f};\n')
    inputFile.write(f'tply = {tply};\n')
    inputFile.write(f'tcoh = {0.0};\n') # harcoded
    
    # Layup
    nply = len(layup)
    inputFile.write(f'nlay = {nply};\n')
    inputFile.write('sq ='+' {')
    for i in range(len(layup)):
        if i != len(layup)-1:
            inputFile.write(f'{layup[i]},')
        else:
            inputFile.write(f'{layup[i]}'+'};\n')
    inputFile.write('tp ='+' {')
    for i in range(len(layup)):
        tclu = layupCLU[i]
        if i != len(layup)-1:
            inputFile.write('tply,')
        else:
            inputFile.write('tply'+'};\n')

    # harcoded
    inputFile.write('coh ='+' {')
    for i in range(len(layup)):
        inputFile.write('0')
        if i == len(layup)-1:
            inputFile.write('};\n')
        else:
            inputFile.write(f',')
            
    return
