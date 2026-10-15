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

def readAlyaMat(file):

    stream = open(file,'r')

    line = stream.readline()

    mat_list = []
    ended = False
    while not ended:
        line = stream.readline()

        if line == 'END_MATERIALS\n':
            ended = True
        elif line == 'MATERIALS\n':
            pass
        else:
            mat_list.append(int(line.split()[1]))

    mat_array = numpy.array(mat_list)

    return max(mat_array)
