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

def readMesh(file):

    stream = open(file, 'r')

    finishedReading = False
    while not finishedReading:

        sectionName = stream.readline().strip()
        print(sectionName)
        if sectionName == '$MeshFormat':
            readMeshFormat(stream)
        elif sectionName == '$Nodes':
            x_id = readNodes(stream)
        else:
            break

    return

def readMeshFormat(stream):
    meshFormat = stream.readline().strip()
    stream.readline().strip()

def readNodes(stream):
    nOfNodes = int(stream.readline().strip())
    print(nOfNodes)
    nodes = numpy.fromfile(stream,float,nOfNodes*4,sep=' ').reshape(nOfNodes, 4)[:,1:].copy()
    stream.readline().strip()

    return
