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
from math import sin, cos, sqrt, pi

def in_situ_strengths(t, loc, e11, e22, nu12, g12, yt, yc, sl, Kplas, Splas, Gsl, g_ic, g_iic):
    """
    In-situ strenghts function 
    """
    ao22 = 2.*(1/e22 - nu12**2/e11)          # Corrected     (Eq. 1 Maimi et al. 2014 or Eq. B.4 Furtado et al. 2019)

    # Initialize variables
    yt_is, sl_is, sl_is = 0., 0., 0.

    # Tensile transverse in-situ strengths
    yt_is1 = sqrt(8.*g_ic/pi/t/ao22)         # For a thin embedded ply
    yt_is2 = 1.78*sqrt(g_ic/pi/t/ao22)       # For a thin outer ply  
    yt_is3 = 1.12*sqrt(2.)*yt                # For a thick ply

    if loc == 'INN':                         # Embedded plies (thin/thick)
        # In-situ matrix tension (Camanho et al. 2006)
        yt_is = max(yt_is1, yt_is3, yt)
        # In-situ shear strength including plasticity (Soto et al. 2018)
        sl_is_thick = sqrt(  (Kplas + 1.)*(2.*sl**2*Kplas + 2.*sl**2 - Splas**2) ) / (Kplas + 1.)
        sl_is_thin  = sqrt(t*(Kplas + 1.)*(pi*(Splas**2)*t + 8.*g12*Gsl*Kplas) ) / ( (Kplas + 1.)*t*sqrt(pi) )
        sl_is = max(sl_is_thick, sl_is_thin, sl)
        # In-situ matrix compression strength (Furtado et al. 2019)
        yc_is = sl_is*yc/sl
    elif loc == 'OUT':                       # Outer plies
        # In-situ matrix tension (Camanho et al. 2006)
        yt_is = max(yt_is2, yt)
        sl_is_out   = sqrt(t*(Kplas + 1.)*(pi*(Splas**2)*t + 4.*g12*Gsl*Kplas) ) / ( (Kplas + 1.)*t*sqrt(pi) )
        # In-situ shear strength including plasticity (Soto et al. 2018)
        sl_is = max(sl_is_out, sl)
        # In-situ matrix compression strength (Furtado et al. 2019)
        yc_is = sl_is*yc/sl
    
    return yt_is, yc_is, sl_is
