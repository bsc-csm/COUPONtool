#!/usr/bin/env python3
#
#  Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.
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
