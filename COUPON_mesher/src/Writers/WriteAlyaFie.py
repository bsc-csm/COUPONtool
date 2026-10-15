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

def writeAlyaFieDat(
        fileName,
        layup_all,
        mat_list_gmsh,
        nregi):
    """
    Write an Alya FIE file containing material orientations.
    """

    layup_all_regions = layup_all * nregi
    fie_list = []

    with open(fileName, 'w') as stream:
        stream.write('FIELD= 1\n')
        for i, icode_gmsh in enumerate(mat_list_gmsh):
            try:
                value = layup_all_regions[icode_gmsh - 1]
                if value == 'i':
                    ori = 0.0
                else:
                    ori = float(value)
            except:
                ori = 0.0
            fie_list.append(ori)
            stream.write(f'{i + 1:d} {ori:.3f}\n')
        stream.write('END_FIELD\n')
        
    stream.close()

    return fie_list

def addGapsAlyaFieDat(
        fileName,
        fie_list,
        elist_gap,
        ifiel):
    """
    Re-write Alya fie
    These are initial state damage variables: d1, d2, d3, d4, d5, d6
    """
    stream = open(fileName, 'w')

    # Orientations
    stream.write('FIELD= 1\n')
    for i in range(len(fie_list)):
        stream.write(f'{i+1} {fie_list[i]}\n')
    stream.write('END_FIELD\n')

    # Damage state
    stream.write(f'FIELD= {ifiel}\n')
    ielem = 0
    for i in range(len(fie_list)):
        ielem_temp = i + 1
        if ielem_temp in elist_gap:
            stream.write(f'{i+1} {1.0} {1.0} {1.0} {1.0} {1.0} {1.0}\n')
        else:
            stream.write(f'{i+1} {0.0} {0.0} {0.0} {0.0} {0.0} {0.0}\n')
    stream.write('END_FIELD\n')
    
    stream.close()
      
    return
