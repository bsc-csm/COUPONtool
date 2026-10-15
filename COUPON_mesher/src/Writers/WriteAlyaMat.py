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

def writeAlyaMatDat_renum0(
        fileName,
        gmsh_mat_list,
        nbcs):
    """
    Write Alya Mat 
    """
    
    stream = open(fileName, 'w')

    stream.write('MATERIALS\n')
    mat_list = []
    for i in range(len(gmsh_mat_list)):
        mat_list.append(gmsh_mat_list[i]-nbcs)
        stream.write(f'{i+1} {gmsh_mat_list[i]-nbcs}\n')
    stream.write('END_MATERIALS\n')
    stream.close()

    return mat_list


def writeAlyaMatDat_renum1(
        fileName,
        layup,
        layup_all,
        mat_list_gmsh,
        gmsh_codes_bulk_dama,
        gmsh_codes_inte_dama,
        gmsh_codes_bulk_elas,
        gmsh_codes_inte_elas,
        gmsh_code_extra,
        gmsh_code_extra2):
    """
    Write Alya Mat 
    """

    stream = open(fileName, 'w')
    stream.write('MATERIALS\n')
    
    mat_list = []
    ielem = 0
    nlay = len(layup)
    for i in range(len(mat_list_gmsh)):
        ielem = i + 1
        icode_gmsh = mat_list_gmsh[i]
        if icode_gmsh in gmsh_codes_bulk_dama:
            # Bulk - damage
            ipos =  gmsh_codes_bulk_dama.index(icode_gmsh)
            pmate = ipos + 1
        elif icode_gmsh in gmsh_codes_inte_dama:
            # Interface - damage
            pmate = nlay + 1
        elif icode_gmsh in gmsh_codes_bulk_elas:
            # Bulk - elastic
            pmate = nlay + 2
        elif icode_gmsh in gmsh_codes_inte_elas:
            # Interface - elastic
            pmate = nlay + 3
        elif icode_gmsh == gmsh_code_extra:
            # Other
            pmate = nlay + 4
        elif icode_gmsh == gmsh_code_extra2:
            # Other
            pmate = nlay + 5
        mat_list.append(pmate)
        stream.write(f'{ielem} {pmate}\n')
        
    stream.write('END_MATERIALS\n')
    stream.close()

    return mat_list


def addGapsAlyaMatDat(
        filename,
        mat_list,
        elist_gap,
        gap_material):
    """
    Write an Alya MATERIALS file replacing the material code of
    elements contained in `elist_gap` with `gap_material`.

    Parameters
    ----------
    filename : str
        Output file.
    mat_list : list[int]
        Original material code for each element.
    elist_gap : iterable[int]
        Element IDs (1-based) that should be assigned the gap material.
    gap_material : int
        Material code for the gap elements.
    """
    
    elist_gap = set(elist_gap)
    with open(filename, "w") as f:
        f.write("MATERIALS\n")
        for ielem, imate in enumerate(mat_list, start=1):
            material = gap_material if ielem in elist_gap else imate
            f.write(f"{ielem} {material}\n")
        f.write("END_MATERIALS\n")

    return
