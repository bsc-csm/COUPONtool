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

def genAlyaSetPlies(eList, kfl_coh, chaArra, cArra, ndecimals):
    
    if kfl_coh == False:
        chaArra = numpy.zeros((len(cArra),2), dtype=int)

    cha_list_ielem = list(chaArra[:,0])
    
    vect = []
    elset_with_coord = []
    for i in range(len(cArra)):
        ielem = cArra[i][0]
        if ielem in cha_list_ielem:
            ipos = cha_list_ielem.index(ielem)
            if chaArra[ipos][1] == 0:
                vect.append(cArra[i][3])
                elset_with_coord.append([ielem, cArra[i][3]])
        else:
            vect.append(cArra[i][3])
            elset_with_coord.append([ielem, cArra[i][3]])

    coords = numpy.unique(numpy.round(vect, decimals=ndecimals))

    elset = numpy.zeros((len(cArra),2), dtype=int)
    for i in range(len(elset)):
        elset[i][0] = i+1
    for i in range(len(elset_with_coord)):
        ielem = elset_with_coord[i][0]
        icoor = elset_with_coord[i][1]
        k, = numpy.where(numpy.isclose(coords, icoor))
        elset[ielem-1][1] = k[0]+1

    return elset
