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

def writeAlyaDat(
        file,
        filename,
        params_sol):
    """
    Alya caseName.dat file
    """

    debug     = params_sol.get('debug',True)
    tf        = float(params_sol['tf'])
    nsteps    = params_sol.get('nsteps', 1000000)
    kfl_timei = str(params_sol.get('TimeIntegration','Explicit'))
    timeInc   = float(params_sol.get('timeInc',1.))
    order     = 1
    
    stream = open(file, 'w')
    
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('RUN_DATA\n')
    stream.write(f'  ALYA:                   {filename:s}\n')
    stream.write('  CODE=                   1\n')
    if debug:
        stream.write('  LIVE_INFO:              SCREEN, COLOR\n')
        stream.write('  LOG_FILE:               ON\n')     
        stream.write('  STATE_FILE:             ON\n')
        stream.write('  TIME_LINE:              ON\n')
        stream.write('  MEMORY_FILE:            ON\n')
        stream.write('  TIMING:                 ON\n')
    else:
        stream.write('  LIVE_INFO:              FILE\n')
        stream.write('  LOG_FILE:               OFF\n')        
        stream.write('  STATE_FILE:             OFF\n')
        stream.write('  TIME_LINE:              OFF\n')
        stream.write('  MEMORY_FILE:            OFF\n')
        stream.write('  TIMING:                 ON\n')
    stream.write('END_RUN_DATA\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('PROBLEM_DATA\n')
    if kfl_timei == 'Explicit':
        stream.write('  TIME_COUPLING:          GLOBAL, FROM_CRITICAL\n')
    elif kfl_timei == 'Implicit':
        stream.write('  TIME_COUPLING:          GLOBAL, PRESCRIBED\n')
    stream.write(f'  TIME_INTERVAL:          {0.0:1.5f} {tf:1.4e}\n')
    if kfl_timei == 'Implicit':
        stream.write(f'  TIME_STEP_SIZE=         {timeInc:1.5f}\n')
    if debug:
        stream.write('  NUMBER_OF_STEPS=        1\n')
    else:
        stream.write(f'  NUMBER_OF_STEPS=        {nsteps}\n')
    stream.write('  MAXIMUM_NUMBER_GLOBAL=  1\n')
    stream.write('  SOLIDZ_MODULE:          ON\n')
    stream.write('  END_SOLIDZ_MODULE\n')
    stream.write('  PARALL_SERVICE:         ON\n')
    stream.write('    OUTPUT_FILE:          OFF\n')
    stream.write('    POSTPROCESS:          MASTER\n')
    stream.write('    PARTITION_TYPE:       FACES\n')
    stream.write('    PARTITIONING:\n')
    stream.write('      METHOD:             METIS\n')
    stream.write('    END_PARTITIONING\n')
    stream.write('  END_PARALL_SERVICE\n')
    stream.write('END_PROBLEM_DATA\n')
    stream.write('$-------------------------------------------------------------------\n')
    if debug:
        if order > 1:
            stream.write('MPI_IO:                   ON\n')
        else:
            stream.write('MPI_IO:                   OFF\n')
    else:
        stream.write('  GEOMETRY:               OFF\n')
    if order > 1:
        stream.write('  POSTPROCESS:            ON\n')
    else:
        stream.write('  POSTPROCESS:            OFF\n')
    stream.write('  RESTART:                OFF\n')
    stream.write('  MERGE:                  OFF\n')
    stream.write('  SYNCHRONOUS:            OFF\n')
    stream.write('END_MPI_IO\n')
    stream.write('$-------------------------------------------------------------------\n')

    stream.close()
