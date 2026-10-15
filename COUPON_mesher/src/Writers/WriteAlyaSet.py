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

def writeAlyaSetDat(fileName,
                    mat_list_gmsh,
                    gmsh_codes_bulk_dama,
                    gmsh_codes_inte_dama,
                    gmsh_codes_bulk_elas,
                    gmsh_codes_inte_elas,
                    node_list_alya,
                    bou_list_alya):
    """
    Write Alya Set file
    """
    stream = open(fileName, 'w')
    
    # Element set 
    writeAlyaElementSet(
        stream,
        mat_list_gmsh,
        gmsh_codes_bulk_dama,
        gmsh_codes_inte_dama,
        gmsh_codes_bulk_elas,
        gmsh_codes_inte_elas
    )
    # Boundary set
    writeAlyaBoundarySet(
        stream,
        bou_list_alya
    )
    # Node set file
    writeAlyaNodeSet(
        stream,
        node_list_alya
    )
    stream.close()
    
    return

def writeAlyaBoundarySet(stream,
                         bou_list):
    """
    Write Alya Boundary set
    """
    stream.write('BOUNDARIES\n')
    iboun = 0
    for i in range(len(bou_list)):
        iboun +=  1
        icode = bou_list[i]
        if icode == 3:    
            stream.write(f'{iboun} {1}\n')
        elif icode == 4:
            stream.write(f'{iboun} {2}\n')
        elif icode == 5:
            stream.write(f'{iboun} {3}\n')
        elif icode == 6:
            stream.write(f'{iboun} {4}\n')
        else:
            stream.write(f'{iboun} {0}\n')
    stream.write('END_BOUNDARIES\n')
    return
                    
def writeAlyaNodeSet(stream,
                     node_list):
    """
    Write Alya Node set 
    """
    stream.write('NODES\n')
    for i in range(len(node_list)):
        inode = node_list[i][0]
        icode = node_list[i][1]
        stream.write(f'{inode} {icode}\n')
    stream.write('END_NODES\n')
    return

def writeAlyaElementSet(stream,
                        mat_list_gmsh,
                        gmsh_codes_bulk_dama,
                        gmsh_codes_inte_dama,
                        gmsh_codes_bulk_elas,
                        gmsh_codes_inte_elas):
    """
    Write Alya Element set
    """
    stream.write('ELEMENTS\n')
    ielem = 0
    for i in range(len(mat_list_gmsh)):
        ielem = i + 1
        icode_gmsh = mat_list_gmsh[i]
        if icode_gmsh in gmsh_codes_bulk_elas or icode_gmsh in gmsh_codes_bulk_dama:
            icode_set = 1
        elif icode_gmsh in gmsh_codes_inte_elas or icode_gmsh in gmsh_codes_inte_dama:
            icode_set = 2
        else:
            icode_set = 0
        stream.write(f'{ielem} {icode_set}\n')
    stream.write('END_ELEMENTS\n')
    
    return
