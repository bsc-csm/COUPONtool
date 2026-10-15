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


def readAlyaGeo(alyaGeoFile):
    """
    Load coordinates
    """
    f = open(alyaGeoFile,'r')
    nList = []
    line = True
    inCOOR = False
    while line:
        line = f.readline()
        if line == '':
            line = False
        else:
            if 'COORDINATES' in line:
                if 'END_COORDINATES' in line:
                    
                    inCOOR = False
                    line = True
                else:
                    inCOOR = True
                    line = True
            else:
                if inCOOR:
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
                else:
                    line = True
    f.close()

    dim = len(nList[0])-1
    x = numpy.array([i[1] for i in nList])
    y = numpy.array([i[2] for i in nList])

    if dim == 2:
        [xmax,ymax]=[x.max(),y.max()]
        [xmin,ymin]=[x.min(),y.min()]
        lx = xmax-xmin
        ly = ymax-ymin
        lz = 0.
    else:
        z = numpy.array([i[3] for i in nList])
        [xmax,ymax,zmax]=[x.max(),y.max(),z.max()]
        [xmin,ymin,zmin]=[x.min(),y.min(),z.min()]
        lx = xmax-xmin
        ly = ymax-ymin
        lz = zmax-zmin
        
    return dim, lx, ly, lz
