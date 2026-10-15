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
import argparse
import shutil
import numpy as num
import os
import yaml

from COUPON_gen.src import COUPONgen
from COUPON_mesher.src import COUPONmsh
from COUPON_solver.src import COUPONsol
from COUPON_gen.src.Operations.operations import copy_file


def runCOUPONtool(parameters_file):
    # Load configuration file
    with open(parameters_file, 'r') as f:
        params = yaml.safe_load(f)

    # Case Name
    JobName = params['General']['JobName']

    # Output folder to store gen, msh and solve of given case
    outputPath = params['General']['output_path']

    # Subforlders of gen, msh and sol
    gen_output = os.path.join(outputPath, JobName, 'gen')
    msh_output = os.path.join(outputPath, JobName, 'msh')
    sol_output = os.path.join(outputPath, JobName)
    exp_output = os.path.join(outputPath, JobName, 'exp')

    # Check if directory exists. If not create.
    for dir in [gen_output, msh_output, sol_output, exp_output]:
        if not os.path.isdir(dir):
            os.makedirs(dir, exist_ok=True)
            
    try:
        fileNameExp   = params['General']['Experiment']['FileName']
        NumExp        = int(params['General']['Experiment']['Number'])
        FolderPathExp = params['General']['Experiment']['FolderPath']
        PathFile = os.path.join(os.getcwd(),FolderPathExp.lstrip('/\\'))
        for iexpe in range(1, NumExp + 1):
            fileName = f"exp-{JobName}-{iexpe:02d}.csv"
            source = os.path.join(PathFile, fileName)
            destination = os.path.join(os.getcwd(), exp_output, fileName)
            shutil.copy2(source, destination)
        fileName = f"exp-{JobName}-mean.csv"
        source = os.path.join(PathFile, fileName)
        destination = os.path.join(os.getcwd(), exp_output, fileName)
        shutil.copy2(source, destination)
    except:
        pass
        
    #-------------------------------------------------------------------
    # COUPON_gen
    #-------------------------------------------------------------------
    
    COUPONgen.COUPON_gen_start(
        JobName,
        gen_output,
        params['COUPON_gen']
    )

    #-------------------------------------------------------------------
    # COUPON_mesher
    #-------------------------------------------------------------------
    
    COUPONmsh.COUPON_msh_start(
        JobName,
        gen_output,
        msh_output,
        params['COUPON_gen'],
        params['COUPON_mesher']
    )
        
    #-------------------------------------------------------------------
    # COUPON_solver
    #-------------------------------------------------------------------
 
    COUPONsol.COUPON_sol_start(
        JobName,
        msh_output,
        sol_output,
        params['General'],
        params['Material'],
        params['COUPON_gen'],
        params['COUPON_mesher'],
        params['COUPON_solver']
    )


if __name__=='__main__':

    COUPONtool_parser = argparse.ArgumentParser(description="Run COUPONtool from configuration file")
    COUPONtool_parser.add_argument('-e', '--exp-file', type=str, required=True, help="Specify the configuration file path")
    args = COUPONtool_parser.parse_args()
    exp_file = args.exp_file
    if os.path.exists(exp_file):
        print(f"The provided experiment file path is: {exp_file}")
    else:
        print(f"Error: The experiment {exp_file} does not exist.")
        exit(1)

    # Run program
    runCOUPONtool(exp_file)
