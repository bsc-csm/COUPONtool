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
import time
import numpy
import os
from math import pi, cos

from COUPON_solver.src.Physics.Setups import *
from COUPON_solver.src.Readers.ReadAlyaMat import readAlyaMat
from COUPON_solver.src.Writers.WriteAlyaDat import writeAlyaDat
from COUPON_solver.src.Writers.WriteAlyaKer import writeAlyaKer
from COUPON_solver.src.Writers.WriteAlyaDom import writeAlyaDom
from COUPON_solver.src.Writers.WriteAlyaPos import writeAlyaPos
from COUPON_solver.src.Writers.WriteAlyaSld import writeAlyaSld
from COUPON_solver.src.Writers.WriteJob import *

VERBOSITY = 1

if VERBOSITY == 1:
    def verbosityPrint(str):
        print(str)
else:
    def verbosityPrint(str):
        pass

def COUPON_sol_setup(geometry,
                     JobName,
                     msh_output,
                     sol_output,
                     params_job,
                     params_mat,
                     params_gen,
                     params_msh,
                     params_sol):
    """
    Alya solver setup
    """

    verbosityPrint('Writing Alya configuration JobNames...')

    # Get inputs
    nregi            = int(params_gen.get('Other', {}).get('Regions', 1))
    kfl_mis          = params_gen.get('Other', {}).get('kfl_mis', False)
    misList          = params_gen.get('Other', {}).get('misList', [[], ])
    kfl_coh          = params_gen.get('Other', {}).get('kfl_coh', False)
    kfl_coh_midplane = params_gen.get('Other', {}).get('kfl_coh_midplane', False)
    kfl_gap          = params_gen.get('Other', {}).get('kfl_gap', False)
    
    nmate = readAlyaMat(os.path.join(msh_output,JobName+'.mat.dat'))
    
    writeAlyaDat(os.path.join(sol_output,JobName+'.dat'), JobName, params_sol)
    writeAlyaDom(os.path.join(sol_output,JobName+'.dom.dat'), JobName, params_gen, params_mat, nmate)
    writeAlyaKer(os.path.join(sol_output,JobName+'.ker.dat'), geometry, params_gen, params_sol) 
    writeAlyaPos(os.path.join(sol_output,JobName+'.post.alyadat'))
    writeAlyaSld(geometry, sol_output, JobName, params_job, params_mat, params_gen, params_msh, params_sol,
                      kfl_coh, kfl_coh_midplane, kfl_gap, nregi)

def COUPON_sol_start(JobName,
                     msh_output,
                     sol_output,
                     params_job,
                     params_mat,
                     params_gen,
                     params_msh,
                     params_sol):

    # Get the start time
    st = time.time()
                
    # Run Alya writer
    
    # Geometry
    try:
        geometry         = params_gen['Geometry']
    except:
        raise ValueError(f"Geometry not found!: {geometry}")
    
    COUPON_sol_setup(geometry,
                     JobName, msh_output, sol_output,
                     params_job, params_mat, params_gen, params_msh, params_sol)
    
    # Get inputs
    totalCPUTimeInHours = params_job.get('Execution_timeHH','02')
    account   = params_job.get('Account','bsc21')
    queueName = params_job.get('QoS','gp_debug')
    CPUS      = int(params_job.get('Cores', 112))
    machine   = params_job.get('Machine','MareNostrum5')
  
    # Run Job writer
    if machine == "MareNostrum5":
        writeRunMN5(os.path.join(sol_output, "runMN5.sbatch"), JobName, totalCPUTimeInHours, queueName, CPUS, account)
        writePosMN5(os.path.join(sol_output, "posMN5.sbatch"), JobName, totalCPUTimeInHours, queueName, CPUS, account)
    elif machine == 'Nord4':
        writeJobNO4(os.path.join(sol_output, "jobNO4.sh"), JobName, totalCPUTimeInHours, queueName, CPUS, account)
    else:
        print('Machine not recognised!')

    # Get the end time
    et = time.time()

    # Get the execution time
    elapsed_time = et - st
    
    if VERBOSITY == 1:
        print('Execution time:', round(elapsed_time,2), 'seconds')
