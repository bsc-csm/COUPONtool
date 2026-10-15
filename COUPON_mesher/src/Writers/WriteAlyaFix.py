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


def writeAlyaFixDat_renum1(fileName, bou_list_gmsh, nmate_gmsh):
    """
    Write Alya Fix.dat 
    """
    
    stream = open(fileName, 'w')
    stream.write('ON_BOUNDARIES\n')
    
    bou_list = []
    iboun = 0
    for i in range(len(bou_list_gmsh)):
        iboun = i + 1
        icode_gmsh = bou_list_gmsh[i]
        icode = icode_gmsh - nmate_gmsh
        bou_list.append(icode)
        stream.write(f'{iboun} {icode}\n')
        
    stream.write('END_ON_BOUNDARIES\n')
    stream.close()

    return bou_list
