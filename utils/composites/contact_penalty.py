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

def contact_penalty_stiffness_clamp_pads(t_hyper, E_hyper, nu_hyper, t_ply, E33_ply):
    """
    Penalty stiffness clamppad
    """
    scale_factor = 0.1
    
    # Constrained normal modulus of the adjacent hyperelastic element
    M_hyper = (E_hyper * (1.0 - nu_hyper) / ((1.0 + nu_hyper) * (1.0 - 2.0 * nu_hyper)))

    # Approximate representative interface stiffness
    K_contact = scale_factor / (t_hyper / M_hyper + t_ply / E33_ply)

    # Default cohesive-contact approximation
    Knn = K_contact
    Kss = K_contact
    Ktt = K_contact

    return Knn, Kss, Ktt
