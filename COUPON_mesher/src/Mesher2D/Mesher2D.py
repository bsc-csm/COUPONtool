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
import os
import time

VERBOSITY = 1

if VERBOSITY == 1:
    def verbosityPrint(str):
        print(str)
else:
    def verbosityPrint(str):
        pass

def mesher2D(fileName, gmshBinFile, gmsh2alya, gen_output, msh_output):
    
    # Get the start time
    t1 = time.time()

    # Define path for geo and msh files
    mshFile = os.path.join(msh_output,fileName+'.msh')
    scriptFile = os.path.join(gen_output,fileName+'.geo')

    # Gmsh
    os.system(f'{gmshBinFile} {scriptFile} -v 0 -2 -o {mshFile}')
        
    t2 = time.time()

    verbosityPrint('Converting mesh to Alya format...')
    os.system(f'{gmsh2alya} {os.path.join(msh_output, fileName)} --bulkcodes --bcs=boundaries')

    t3 = time.time()
        
    if VERBOSITY == 1:
        print('Mesh generation time:', round(t2 - t1, 2), 'seconds')
        print('Mesh conversion time:', round(t3 - t2, 2), 'seconds')
        print('Total execution time:', round(t3 - t1, 2), 'seconds')

    return
