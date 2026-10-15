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

VERBOSITY = 0

if VERBOSITY == 1:
    def verbosityPrint(str):
        print(str)
else:
    def verbosityPrint(str):
        pass

def readAlyaGeoDat(alyaGeoFile):
    """
    Load coordinates, element connectivities and boundaries
    """
    f = open(alyaGeoFile,'r')
    eList = []
    nList = []
    bList = []
    line = True
    inELEM = False
    inCOOR = False
    inBOUN = False
    while line:
        line = f.readline()
        if line == '':
            verbosityPrint('End of file')
            line = False
        else:
            if 'ELEMENTS' in line:
                verbosityPrint('Reading ELEMENTS section ...')
                if 'END_ELEMENTS' in line:
                    verbosityPrint('Finished END_ELEMENTS section')
                    inELEM = False
                    line = True
                else:
                    inELEM = True
                    line = True
            elif 'COORDINATES' in line:
                verbosityPrint('Reading COORDINATES section ...')
                if 'END_COORDINATES' in line:
                    verbosityPrint('Finished END_COORDINATES section')
                    inCOOR = False
                    line = True
                else:
                    inCOOR = True
                    line = True
            elif 'BOUNDARIES' in line:
                verbosityPrint('Reading BOUNDARIES section ...')
                if 'END_BOUNDARIES' in line:
                    verbosityPrint('Finished END_BOUNDARIES section')
                    inBOUN = False
                    line = True
                else:
                    inBOUN = True
                    line = True
            else:
                if inELEM:
                    stripline = line.strip().split()
                    s = [int(i) for i in stripline]
                    eList.append(s)
                    line = True
                elif inCOOR:
                    stripline = line.strip().split()
                    nodeLine = []
                    for i in range(len(stripline)):
                        if i == 0:
                            ivalue = int(stripline[i])
                        else:
                            ivalue = float(stripline[i])
                        nodeLine.append(ivalue)
                    nList.append(nodeLine)
                    line = True
                elif inBOUN:
                    stripline = line.strip().split()
                    s = [int(i) for i in stripline]
                    bList.append(s)
                    line = True
                else:
                    line = True
    f.close()
    # Sort list
    eList = sorted(eList, key=lambda eList_entry: eList_entry[0])
    
    return nList, eList, bList
