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
import numpy as np

def createMisalignement(
        layup,
        misList):
    """
    Add misalignment at specific plies
    """
    layup_with_mis = np.array(layup)
    for i in range(len(misList)):
        ilayer = int(misList[i][0])
        imisal = float(misList[i][1])
        layup_with_mis[ilayer-1] = layup[ilayer-1] + imisal
    layup_new = layup_with_mis.tolist()
        
    return layup_new
