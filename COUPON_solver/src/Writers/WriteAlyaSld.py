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

from COUPON_solver.src.Writers.dcb3d import *
from COUPON_solver.src.Writers.oho3d import *
from COUPON_solver.src.Writers.ohoSym2d import *
from COUPON_solver.src.Writers.pan3d import *

from COUPON_solver.src.Writers.WritePos import *

def writeAlyaSld(
        geometry,
        sol_output,
        JobName,
        params_job,
        params_mat,
        params_gen,
        params_msh,
        params_sol,
        kfl_coh,
        kfl_coh_midplane,
        kfl_gap,
        nregi):
    """
    Alya solid mechanics file setup
    """
    
    if geometry == 'open-hole' or geometry == 'open-hole-two-regions' or geometry == 'open-hole-two-regions-symm':

        writeAlyaSld_OH(os.path.join(sol_output,JobName+'.sld.dat'), JobName,
                        params_job, params_gen, params_mat, params_msh, params_sol,
                        kfl_coh, kfl_coh_midplane, kfl_gap, nregi)
        writePosOH( os.path.join(sol_output, "plot_f-d.p"), JobName)

    elif geometry == 'pan-flat' or geometry == 'pan-singly-curved' or geometry == 'pan-doubly-curved':
        
        writeAlyaSld_PAN(os.path.join(sol_output,JobName+'.sld.dat'), JobName,
                        params_job, params_gen, params_mat, params_msh, params_sol,
                        kfl_coh, kfl_coh_midplane, kfl_gap, nregi)
        
    else:

        raise ValueError(f"Solid Mechanics configuration for {geometry} not found!")

    return
