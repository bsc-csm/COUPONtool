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
from math import sqrt, pi

def interface_strengths_Turon2006_with_engineering_solution(E22, G12, YT, SL, G_IC, G_IIC, NCE, le):
    """
    Interface strengths for same penalty stiffness in normal and shear (2006)
    """
    ratio = sqrt(G_IIC/G_IC)
    # Turon et al. 2006 and 2010
    tau_I_mesh = sqrt(9.*pi*E22*G_IC/32./NCE/le)
    tau_I_bar = min(YT, SL/ratio, tau_I_mesh)
    tau_II_bar = tau_I_bar*ratio
    
    return tau_I_bar, tau_II_bar

def interface_strengths_Turon2018_with_engineering_solution(E22, G12, YT, SL, G_IC, G_IIC, NCE, le):
    """
    Interface strengths for mode-dependent stiffness formulation (2018)
    """
    # Turon et al. 2010 and 2018
    tau_I_bar = min(YT, sqrt(9.*pi*E22*G_IC/32./NCE/le))
    tau_II_bar = min(SL, sqrt(9.*pi*G12*G_IIC/32./NCE/le))

    # To keep the same ratio
    #r = min(tau_I_bar/YT, tau_II_bar/SL)

    #tau_I_bar = r * YT
    #tau_II_bar = r * SL

    return tau_I_bar, tau_II_bar
