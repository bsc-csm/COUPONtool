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
import numpy

def removeElementsfromAlyaEleDat(fileName, eList, elist_gap):
    """Remove elements from Alya Geo.
    """
    stream = open(fileName, 'w')
    
    stream.write('ELEMENTS\n')

    ielem = 0
    for i in range(len(eList)):
        ielem_temp = eList[i][0]
        if ielem_temp in elist_gap:
            pass
        else:
            ielem += 1
            stream.write(f'{ielem} {eList[i][1]} {eList[i][2]} {eList[i][3]} {eList[i][4]} {eList[i][5]} {eList[i][6]} {eList[i][7]} {eList[i][8]}\n')
            
    stream.write('END_ELEMENTS')
    
    stream.close()
    
    return

def removeElementsfromAlyaDimDat(fileName, nelem):
    """ Edit dims alya dat
    """

    with open(fileName, 'r') as stream:
        lines = stream.readlines()

    with open(fileName, 'w') as stream:
        ielem = 0
        for line in lines:
            if line.split()[0] == 'ELEMENTS':
                parts = line.split()
                stream.write(f'ELEMENTS {nelem}\n')
            else:
                stream.write(line)
    return

def writeAlyaCooDat(fileName, newCooName, newBouName):
    """ Edit dims alya dat
    """

    stream = open(fileName,'r')

    line = stream.readline()

    coo_list = []
    bou_list = []
    ended = False
    inCOO = False
    inBOU = False
    while not ended:
        line = stream.readline()
        if line.split()[0] == 'ELEMENTS':
            inCOO = False
            pass
        elif line.split()[0] == 'END_ELEMENTS':
            inCOO = False
            pass
        elif line.split()[0] == 'NODES_PER_ELEMENT':
            inCOO = False
            pass
        elif line.split()[0] == 'END_NODES_PER_ELEMENT':
            inCOO = False
            pass
        elif line.split()[0] == 'COORDINATES':
            inCOO = True
            pass
        elif line.split()[0] == 'END_COORDINATES':
            inCOO = False
            pass
        elif line.split()[0] == 'BOUNDARIES':
            inBOU = True
            inCOO = False
        elif line.split()[0] == 'END_BOUNDARIES':
            ended = True
        else:
            if inCOO:
                coo_list.append([float(i) for i in line.split()])
            if inBOU:
                bou_list.append([int(i) for i in line.split()])
                

    coo_array = numpy.array(coo_list)
    bou_array = numpy.array(bou_list)

    stream.close()
    
    with open(newCooName, 'w') as stream:
        stream.write('COORDINATES\n')
        inode = 0
        for i in range(len(coo_array)):
            inode += 1
            stream.write(f'{inode} {coo_array[i][1]}  {coo_array[i][2]}  {coo_array[i][3]} \n')
            
        stream.write('END_COORDINATES\n')

    stream.close()

    with open(newBouName, 'w') as stream:
        stream.write('BOUNDARIES\n')
        for i in range(len(bou_array)):
            stream.write(f'{bou_array[i][0]} {bou_array[i][1]}  {bou_array[i][2]}  {bou_array[i][3]} {bou_array[i][4]} \n')
            
        stream.write('END_BOUNDARIES\n')

    stream.close()

    return
