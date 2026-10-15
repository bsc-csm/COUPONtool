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
def getListNodesUsingThresholdDirectionZ(coo_list, threshold):
    """
    Get list of nodes using a bounding box
    """
    listNodes = []
    for i in range(len(coo_list)):
        inode = coo_list[i][0]
        z = coo_list[i][3]
        if z > threshold:
            listNodes.append(inode)
    return listNodes

def translationListOfNodesDirectionZ(cooList, listNodesToTraslate, tcoh):
    """
    Traslate a list of Nodes
    """
    cooListNew = []
    for i in range(len(cooList)):
        inode = cooList[i][0]
        x = cooList[i][1]
        y = cooList[i][2]
        z = cooList[i][3]
        if inode in listNodesToTraslate:
            z = z - tcoh
        cooListNew.append([inode, x, y, z])
    return cooListNew

def modifyAlyaCOORDINATESDirectionZ(fileName, cooListNew):
    """
    Modify Alya COORDINATES
    """
    # Reading the file
    with open(fileName, 'r') as file:
        lines = file.readlines()
        
    # Iterate through lines and update the coordinates
    ipos = 0
    inCOOR = False
    for i, line in enumerate(lines):
        if line.startswith('COORDINATES'):
            inCOOR = True
        elif line.startswith('END_COORDINATES'):
            inCOOR = False
        elif inCOOR:
            ipos += 1
            replacement_values = ' '.join(map(str, cooListNew[ipos-1][:]))
            lines[i] = f'{replacement_values}\n'

    # Write the updated content back to the file
    with open(fileName, 'w') as file:
        file.writelines(lines)
    
    return

