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

def writeAlyaChaDat(
        fileName,
        mat_list_gmsh,
        gmsh_codes_inte_dama,
        gmsh_codes_inte_elas,
        gmsh_mat_code_extra2):
    """
    Write Alya Cha
    """
    
    stream = open(fileName, 'w')
    stream.write('CHARACTERISTICS, ELEMENTS\n')
    
    cha_list = []
    ielem = 0
    for i in range(len(mat_list_gmsh)):
        ielem = i + 1
        icode_gmsh = mat_list_gmsh[i]
        if icode_gmsh in gmsh_codes_inte_dama or icode_gmsh in gmsh_codes_inte_elas or icode_gmsh == gmsh_mat_code_extra2:
            icode = 7
        else:
            icode = 0
        cha_list.append(icode)
        stream.write(f'{ielem} {icode}\n')
            
    stream.write('END_CHARACTERISTICS')
    stream.close()

    return cha_list
