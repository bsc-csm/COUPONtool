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
def writeAlyaPos(
        file):
    """
    Alya caseName.post.alyadat file
    """
    
    stream = open(file, 'w')

    stream.write('$-------------------------------------------------------------------\n')
    stream.write('DATA\n')
    stream.write('  FORMAT:                   ENSIGHT\n')
    stream.write('  MARK_ELEMENTS:            TYPE\n')
    stream.write('  ELIMINATE_BOUNDARY_NODES: YES\n')
    stream.write('  MULTIPLE_FILE:            OFF\n')
    stream.write('  BOUNDARY:                 ON\n')
    stream.write('  SUBDOMAINS, ALL\n')
    stream.write('  END_SUBDOMAINS\n')
    stream.write('$  SUBDOMAINS\n')
    stream.write('$     1\n')
    stream.write('$  END_SUBDOMAINS\n')
    stream.write('$  ONLY_STEP\n')
    stream.write('$      1\n')
    stream.write('$  END_ONLY_STEP\n')
    stream.write('END_DATA\n')
    stream.write('$-------------------------------------------------------------------\n')

    stream.close()

    
