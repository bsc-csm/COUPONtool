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

def writeRunMN5(
        file,
        jobName,
        totalCPUTimeInHours,
        queueName,
        CPUS,
        account):
    """
    Run sbatch file
    """
    
    stream = open(file, 'w')

    stream.write('#!/usr/bin/env bash\n')
    stream.write('#\n')
    stream.write('#########################################\n')
    stream.write('#  Submit job in MareNostrum5\n')
    stream.write('#  Usage:\n')
    stream.write('#     $ sbatch run.sbatch\n')
    stream.write('#########################################\n')
    stream.write('#\n')
    stream.write(f'#SBATCH --job-name={jobName}\n')
    stream.write('#SBATCH --chdir=.\n')
    stream.write('#SBATCH --error=%j.err\n')
    stream.write('#SBATCH --output=%j.out\n')
    stream.write(f'#SBATCH --account={account}\n')
    stream.write(f'#SBATCH --qos={queueName}\n')
    stream.write(f'#SBATCH --ntasks={CPUS}\n')
    stream.write('#SBATCH --cpus-per-task=1\n')
    stream.write(f'#SBATCH --time={totalCPUTimeInHours}:00:00\n')
    stream.write('#\n')
    stream.write('#########################################\n')
    stream.write('# Load modules, define paths and executable\n')
    stream.write('#########################################\n')
    stream.write('#\n')
    stream.write('module purge\n')
    stream.write('module load gcc/13.2.0 openmpi/4.1.5-gcc\n')
    stream.write('#\n')
    stream.write('ALYAPATH="/home/bsc/bsc021946/alya/alya-inelastic/15-update-plasticity-implementation-of-melro-model/build_x/src/alya/alya"\n')
    stream.write(f'PROBLEMNAME={jobName}\n')
    stream.write('#\n')
    stream.write('#########################################\n')
    stream.write('# Launch job\n')
    stream.write('#########################################\n')
    stream.write('#\n')
    stream.write('srun $ALYAPATH $PROBLEMNAME\n')
    
    stream.close()

    return

def writePosMN5(
        file,
        jobName,
        totalCPUTimeInHours,
        queueName,
        CPUS,
        account):
    """
    Postprocess sbatch file
    """
    
    stream = open(file, 'w')

    stream.write('#!/usr/bin/env bash\n')
    stream.write('#\n')
    stream.write('#########################################\n')
    stream.write('#  Submit job in MareNostrum5\n')
    stream.write('#  Usage:\n')
    stream.write('#     $ sbatch run.sbatch\n')
    stream.write('#########################################\n')
    stream.write('#\n')
    stream.write('#SBATCH --job-name=post\n')
    stream.write('#SBATCH --chdir=.\n')
    stream.write('#SBATCH --error=%j.err\n')
    stream.write('#SBATCH --output=%j.out\n')
    stream.write(f'#SBATCH --account={account}\n')
    stream.write(f'#SBATCH --qos={queueName}\n')
    stream.write('#SBATCH --ntasks=1\n')
    stream.write('#SBATCH --cpus-per-task=1\n')
    stream.write(f'#SBATCH --time={totalCPUTimeInHours}:00:00\n')
    stream.write('#\n')
    stream.write('#########################################\n')
    stream.write('# Load modules, define paths and executable\n')
    stream.write('#########################################\n')
    stream.write('#\n')
    stream.write('module purge\n')
    stream.write('module load gcc/13.2.0 openmpi/4.1.5-gcc\n')
    stream.write('#\n')
    stream.write(f'PROBLEMNAME={jobName}\n')
    stream.write('#\n')
    stream.write('#########################################\n')
    stream.write('# Launch job\n')
    stream.write('#########################################\n')
    stream.write('#\n')
    stream.write('alya2pos $PROBLEMNAME\n')
    
    stream.close()

    return


def writeJobNO3(file, jobName, totalCPUTimeInHours, queueName, CPUS, account):
    """ Runner queueNO3.sh file
    """
    
    stream = open(file, 'w')

    stream.write('#!/bin/bash\n')
    stream.write('#\n')
    stream.write('#  Submit jobs in NO3\n')
    stream.write('#     sbatch < job.sh\n')
    stream.write('#\n')
    stream.write(f'#SBATCH --job-name={jobName}\n')
    stream.write('#SBATCH --chdir=.\n')
    stream.write('#SBATCH --error=%j.err\n')
    stream.write('#SBATCH --output=%j.out\n')
    stream.write(f'#SBATCH --account={account}\n')
    stream.write(f'#SBATCH --qos={queueName}\n')
    stream.write(f'#SBATCH --ntasks={CPUS}\n')
    stream.write('#SBATCH --cpus-per-task=1\n')
    stream.write('#SBATCH --ntasks-per-node=16\n')
    stream.write('##SBATCH --constraint=highmem\n')
    stream.write(f'#SBATCH --time={totalCPUTimeInHours}:00:00\n')
    stream.write('#\n')
    stream.write('# Load modules for the executable\n')
    stream.write('#\n')
    stream.write('module purge\n')
    stream.write('module load intel/2021.4 impi/2021.4\n')
    stream.write('#\n')
    stream.write('ALYAPATH="/gpfs/projects/bsce81/alya/builds/Alya_no3.x"\n')
    stream.write(f'PROBLEMNAME={jobName}\n')
    stream.write('#\n')
    stream.write('# Launches ALYA\n')
    stream.write('#\n')
    stream.write('srun $ALYAPATH $PROBLEMNAME\n')
    
    stream.close()

    return

def writeJobNO4(file, jobName, totalCPUTimeInHours, queueName, CPUS, account):
    """ Runner queueNO3.sh file
    """
    
    stream = open(file, 'w')

    stream.write('#!/bin/bash\n')
    stream.write('#\n')
    stream.write('#  Submit jobs in NO3\n')
    stream.write('#     sbatch < job.sh\n')
    stream.write('#\n')
    stream.write(f'#SBATCH --job-name={jobName}\n')
    stream.write('#SBATCH --chdir=.\n')
    stream.write('#SBATCH --error=%j.err\n')
    stream.write('#SBATCH --output=%j.out\n')
    stream.write(f'#SBATCH --account={account}\n')
    stream.write(f'#SBATCH --qos={queueName}\n')
    stream.write(f'#SBATCH --ntasks={CPUS}\n')
    stream.write(f'#SBATCH --time={totalCPUTimeInHours}:00:00\n')
    stream.write('#\n')
    stream.write('# Load modules for the executable\n')
    stream.write('#\n')
    stream.write('module purge\n')
    stream.write('module load intel/2021.4 impi/2021.4\n')
    stream.write('#\n')
    stream.write('ALYAPATH="/gpfs/projects/bsce81/alya/builds/Alya_no3.x"\n')
    stream.write(f'PROBLEMNAME={jobName}\n')
    stream.write('#\n')
    stream.write('# Launches ALYA\n')
    stream.write('#\n')
    stream.write('srun $ALYAPATH $PROBLEMNAME\n')
    
    stream.close()

    return
