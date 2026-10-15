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
def writeElementType(file, type_e, nOfLevels):

    stream = open(file, 'w')

    stream.write('CHARACTERISTICS, ELEMENTS\n')

    iHex = 1
    for iLevel in range(nOfLevels):
        for type in type_e:
            stream.write(f'{iHex} {type}\n')
            iHex += 1

    stream.write('END_CHARACTERISTICS\n')

    stream.close()

def removeElementsfromAlyaChaDat(fileName, elist_gap):
    """Remove elements from Alya Cha.
    """
    with open(fileName, 'r') as stream:
        lines = stream.readlines()

    with open(fileName, 'w') as stream:
        ielem = 0
        for line in lines:
            if line == 'CHARACTERISITCS, ELEMENTS':
                pass
            elif line.split()[0] == 'END_CHARACTERISTICS':
                pass
            else:
                parts = line.split()
                if int(parts[0]) in elist_gap:
                    pass
                else:
                    icode = int(parts[1])
                    ielem += 1
                    line = f'{ielem} {icode}\n'
            stream.write(line)
  
    stream.close()
    
    return
