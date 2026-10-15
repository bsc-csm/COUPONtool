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
import numpy as np

from ..Writers.WriteAlyaMat import addGapsAlyaMatDat
from ..Writers.WriteAlyaFie import addGapsAlyaFieDat

def centerOfGravityHEX08(xArr,yArr,zArr):

    xc = sum(xArr)/8.
    yc = sum(yArr)/8.
    zc = sum(zArr)/8.
    
    return [xc,yc,zc]

def listCentroids(eList, nDict):

    cArr, cDict = [], []
    for i in range(len(eList)):
        ielem = eList[i][0]
        x, y, z = [],[],[]
        for ipoin in eList[i][1:]:
            pointCoord = nDict[ipoin]
            x.append(pointCoord[0])
            y.append(pointCoord[1])
            z.append(pointCoord[2])
        elemCentroid = centerOfGravityHEX08(x,y,z)
        arraCentroid =  [ielem] + list(elemCentroid)
        cArr.append(arraCentroid)
        
    cDict = from_array_to_dict(cArr)
         
    return cArr, cDict

def from_array_to_dict(array):
    """
    Input    : array : A 2D-dimensional array
    Output   : A dictionary considering in which the key is the first item of the
               row array
    Example  : I = [[1,2,3],[4,5,6],[7,8,9]] -> O = {1 : [2,3], 4 : [5,6], 7 : [8,9]}
    """
    r = dict()
    for x in array:
        r[int(x[0])] = np.array(x[1:])
    return r

def create_gap_nocoh(layup, L, W, tply, gapPosition, gapWidth, gapLocation, elist_candidates):
    """
    Create gaps function
    Last revision: July 2026
    """
    # Gap (prism) angle (ply orientation)
    rotation_angle = np.radians(float(layup[gapLocation-1]))
    rotation_matrix = np.array([
        [np.cos(rotation_angle), -np.sin(rotation_angle), 0.],
        [np.sin(rotation_angle),  np.cos(rotation_angle), 0.],
        [0., 0., 1.]])

    # Gap (prism) origin
    print(L)
    prism_dimensions = np.array([L*2, gapWidth, tply])
    print(prism_dimensions)
    if rotation_angle <= 45.0:
        prism_center = np.array([0., gapPosition, tply*(gapLocation) - tply/2.])
    else:
        prism_center = np.array([gapPosition, 0., tply*(gapLocation) - tply/2.])
        
    elem_list_gap = []
    for i in range(len(elist_candidates)):
        ielem = elist_candidates[i][0]
        x = elist_candidates[i][1]
        y = elist_candidates[i][2]
        z = elist_candidates[i][3]
        point_to_check = np.array([x, y, z])
        result = is_point_inside_rotated_prism(point_to_check, prism_center, prism_dimensions, rotation_matrix)
        if result:
            elem_list_gap.append(ielem)
            #print(f"The point {point_to_check} which belongs to element {ielem} is inside the prism: {result}")
    
    return elem_list_gap

def create_gap_wtcoh(layup, L, W, tply, tcoh, gapPosition, gapWidth, gapLocation, elist_candidates, kfl_coh_midplane):
    """
    Create gaps function
    Last revision: July 2026
    """
    # Gap (prism) angle (ply orientation)
    rotation_angle = np.radians(float(layup[gapLocation-1]))
    rotation_matrix = np.array([
        [np.cos(rotation_angle), -np.sin(rotation_angle), 0.],
        [np.sin(rotation_angle),  np.cos(rotation_angle), 0.],
        [0., 0., 1.]])

    # Gap (prism) origin
    prism_dimensions = np.array([L*2, gapWidth, tply-tcoh*2]) # The thickness of the prism is less than tply and based on tcoh
    if kfl_coh_midplane:
        if rotation_angle <= 1.0e-8: # O degree ply
            prism_center = np.array([0., gapPosition, tply*(gapLocation) + tcoh*(gapLocation-1) - tply/2.])
        else:
            prism_center = np.array([gapPosition, 0., tply*(gapLocation) + tcoh*(gapLocation-1) - tply/2.])
    else:
        if rotation_angle <= 1.0e-8: # 0 degree ply
            if gapLocation <= int(len(layup)/2): # Below midplane
                prism_center = np.array([0., gapPosition, tply*(gapLocation) + tcoh*(gapLocation-1) - tply/2.])
            else:                                # Above midplane
                prism_center = np.array([0., gapPosition, tply*(gapLocation) + tcoh*(gapLocation-2) - tply/2.])
        else:
            if gapLocation <= int(len(layup)/2): # Below midplane
                prism_center = np.array([gapPosition, 0., tply*(gapLocation) + tcoh*(gapLocation-1) - tply/2.])
            else:                                # Above midplane
                prism_center = np.array([gapPosition, 0., tply*(gapLocation) + tcoh*(gapLocation-2) - tply/2.])
        
    elem_list_gap = []
    for i in range(len(elist_candidates)):
        ielem = elist_candidates[i][0]
        x = elist_candidates[i][1]
        y = elist_candidates[i][2]
        z = elist_candidates[i][3]
        point_to_check = np.array([x, y, z])
        result = is_point_inside_rotated_prism(point_to_check, prism_center, prism_dimensions, rotation_matrix)
        if result:
            elem_list_gap.append(ielem)
            #print(f"The point {point_to_check} which belongs to element {ielem} is inside the prism: {result}")
    
    return elem_list_gap

def get_element_list_layer_wtcoh(layup, ilayer, nList, eList, kfl_coh_midplane):
    """
    Get element list from mesh without cohesive elements
    Last revision: July, 2026
    """
    nply = len(layup)
    if kfl_coh_midplane:
        nlayers = nply + (nply - 1)
    else:
        nlayers = nply + (nply - 2)
    nelem = len(eList)
    nelem_layer = int(nelem/nlayers)
    
    if ilayer == 1:
        ipos = ilayer
    else:
        if kfl_coh_midplane:         
            ipos = ilayer + (ilayer - 1)
        else:    
            if ilayer <= int(nply/2):          # Below midplane
                ipos = ilayer + (ilayer - 1)
            else:                              # Above midplane
                ipos = ilayer + (ilayer - 2)
                   
    elco_list_layer = eList[(ipos-1)*nelem_layer:(ipos-1)*nelem_layer+nelem_layer]

    return elco_list_layer

def get_element_list_layer_nocoh(layup, ilayer, nList, eList):
    """
    Get element list from mesh without cohesive elements
    Last revision: October, 2026
    """
    nply = len(layup)
    nlayers = nply
    nelem = len(eList)
    nelem_layer = int(nelem/nlayers)
    ipos = ilayer-1
    elco_list_layer = eList[ipos*nelem_layer:ipos*nelem_layer+nelem_layer]
    return elco_list_layer
    
def is_point_inside_rotated_prism(point, prism_center, prism_dimensions, rotation_matrix):
    """
    Check if a 3D point is inside a rotated rectangular prism with rotation around its center of gravity.

    Parameters:
    - point: Tuple (x, y, z) representing the coordinates of the point
    - prism_center: Tuple (x, y, z) representing the coordinates of the prism's center of gravity
    - prism_dimensions: Tuple (length, width, height) representing the dimensions of the prism
    - rotation_matrix: 3x3 NumPy array representing the rotation matrix of the prism

    Returns:
    - True if the point is inside the rotated prism, False otherwise
    """
    # Translate the point and prism center by the negative prism_center
    translated_point = np.subtract(point, prism_center)

    # Apply the inverse rotation to the translated point
    rotated_point = np.dot(np.linalg.inv(rotation_matrix), translated_point)

    # Check if the rotated point is inside the axis-aligned prism
    is_inside_axis_aligned_prism = all(-prism_dimensions[i]/2 <= rotated_point[i] <= prism_dimensions[i]/2 for i in range(3))

    return is_inside_axis_aligned_prism


def create_gaps_as_a_new_material(fileName, outputPath, layup, L, W, T_LAY, t_coh, gapList, nDict, coo_list, ele_list, mat_list, fie_list, cha_list, kfl_coh, kfl_coh_midplane):
    """
    Last revision: July, 2026
    """
    list_elements_to_gap = []
    for i in range(len(gapList)):
        gapLocation = int(gapList[i][0]) 
        gapPosition = float(gapList[i][1])    
        gapWidth    = float(gapList[i][2])
        if kfl_coh:
            eList_layer = get_element_list_layer_wtcoh(layup, gapLocation, coo_list, ele_list, kfl_coh_midplane)
        else:
            eList_layer = get_element_list_layer_nocoh(layup, gapLocation, coo_list, ele_list)
        cArra, cDict = listCentroids(eList_layer, nDict)
        if kfl_coh:
            eList_gap = create_gap_wtcoh(layup, L, W, T_LAY, t_coh, gapPosition, gapWidth, gapLocation, cArra, kfl_coh_midplane)
        else:
            eList_gap = create_gap_nocoh(layup, L, W, T_LAY, gapPosition, gapWidth, gapLocation, cArra)
        if not eList_gap:
            print("No elements found for gap No.",i+1)
            exit()
        for ielem in eList_gap:
            list_elements_to_gap.append(ielem)

    imate = max(mat_list) + 1
    addGapsAlyaMatDat(os.path.join(outputPath,fileName+'.mat.dat'), mat_list, list_elements_to_gap, imate)
    addGapsAlyaFieDat(os.path.join(outputPath,fileName+'.fie.dat'), fie_list, list_elements_to_gap, 2)
        
    return
