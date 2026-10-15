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

def writePosOH(file,
               jobName):
    """
    Gnuplot plot_f-d.p file
    """
    
    stream = open(file, 'w')

    stream.write('set   autoscale                        # scale axes automatically\n')
    stream.write('unset log                              # remove any log-scaling\n')
    stream.write('unset label                            # remove any previous labels\n')
    stream.write('set xtic auto                          # set xtics automatically\n')
    stream.write('set ytic auto                          # set ytics automatically\n')

    stream.write('set xlabel "Displacement [mm]"\n')
    stream.write('set ylabel "Force (kN]"\n')
    
    stream.write('set key right top\n')
    stream.write('set grid\n')
    stream.write('set size square\n')

    stream.write('#\n')
    stream.write('# define line styles using explicit rgbcolor names\n')
    stream.write('#\n')
    stream.write('#set for [i=1:3] linetype i dashtype i\n')
    stream.write('set style line 1 lt 1 lc rgb "black" lw 3.5 pt 2\n')
    stream.write('set style line 2 lt 1 lc rgb "red" lw 3.5 pt 2\n')
    stream.write('set style line 3 lt 1 lc rgb "blue" lw 1.5 pt 2\n')

    stream.write(f'plot "{jobName}-reaction.sld.res" using ($2):($5*1e-3) title "Alya reaction" with lines ls 1\n')

    stream.close()

    return

