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

def writeAlyaDom(
        file,
        filename,
        params_gen,
        params_mat,
        nmate):
    """
    Alya caseName.dom.dat file
    """

    ndime    = int(params_gen['Dimension'])
    kfl_mate = str(params_mat['kfl_mate'])
    kfl_coh = params_gen.get('Other', {}).get('kfl_coh', False)
    kfl_gap = params_gen.get('Other', {}).get('kfl_gap', False)
    eltyp = 0
    integration = 'reduced'
    order = 1
     
    stream = open(file, 'w')

    stream.write('$-------------------------------------------------------------------\n')
    stream.write('DIMENSIONS\n')
    stream.write('  INCLUDE ./msh/%s.dims.dat\n' % filename)
    stream.write('  SPACE_DIMENSIONS  = %d\n' % ndime)
    if ndime == 2:
        if eltyp == 0:
            if order == 1:
                stream.write('  TYPES_OF_ELEMENTS = TRI03\n')
            elif order == 2:
                stream.write('  TYPES_OF_ELEMENTS = TRI06\n')
            elif order == 3:
                stream.write('  TYPES_OF_ELEMENTS = TRI10\n')
            elif order == 4:
                stream.write('  TYPES_OF_ELEMENTS = TRI15\n')
            else:
                print('Element type not programmed!')
                exit()
        elif eltyp == 1:
            if order == 1:
                stream.write('  TYPES_OF_ELEMENTS = QUA04\n')
            elif order == 2:
                stream.write('  TYPES_OF_ELEMENTS = QUA09\n')
    elif ndime == 3:
        stream.write('  TYPES_OF_ELEMENTS = HEX08\n')
    stream.write('  MATERIALS         = %d\n' % nmate)
    if kfl_mate == 'orthotropic':
        if kfl_gap:
            stream.write('  FIELDS            = 2\n')
            stream.write('    FIELD= 1, DIMENSIONS= %d, ELEMENTS\n' % (1))
            stream.write('    FIELD= 2, DIMENSIONS= %d, ELEMENTS\n' % (6))
            stream.write('  END_FIELDS\n')
        else:
            stream.write('  FIELDS            = 1\n')
            stream.write('    FIELD= 1, DIMENSIONS= %d, ELEMENTS\n' % (1))
            stream.write('  END_FIELDS\n')
    stream.write('END_DIMENSIONS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('STRATEGY\n')
    stream.write('  INTEGRATION_RULE:                OPEN\n')
    if integration == "reduced":
        stream.write('  DOMAIN_INTEGRATION_POINTS=       1\n')
    else:
        stream.write('  DOMAIN_INTEGRATION_POINTS=       0\n')
    if ndime == 2:
        stream.write('  SCALE:                           XSCAL= 1.0 YSCAL= 1.0\n')
        stream.write('  TRANSLATION:                     XTRAN= 0.0 YTRAN= 0.0\n')
    elif ndime == 3:
        stream.write('  SCALE:                           XSCAL= 1.0 YSCAL= 1.0 ZSCAL= 1.0\n')
        stream.write('  TRANSLATION:                     XTRAN= 0.0 YTRAN= 0.0 ZTRAN= 0.0\n')
    stream.write('  EXTRAPOLATE_BOUNDARY_CONDITIONS: ON\n')
    stream.write('  BOUNDARY_ELEMENT:                OFF\n')
    stream.write('END_STRATEGY\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('GEOMETRY\n')
    stream.write('  INCLUDE ./msh/%s.geo.dat\n' % filename)
    stream.write('  INCLUDE ./msh/%s.mat.dat\n' % filename)
    if kfl_coh:
        stream.write('  INCLUDE ./msh/%s.cha.dat\n' % filename)
    stream.write('END_GEOMETRY\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('SETS\n')
    stream.write('  INCLUDE ./msh/%s.set.dat\n' % filename)
    stream.write('END_SETS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('BOUNDARY_CONDITIONS\n')
    stream.write('  INCLUDE ./msh/%s.fix.dat\n' % filename)
    stream.write('END_BOUNDARY_CONDITIONS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('FIELDS\n')
    if kfl_mate == 'orthotropic':
        stream.write('  INCLUDE ./msh/%s.fie.dat\n' % filename)
    stream.write('END_FIELDS\n')
    stream.write('$-------------------------------------------------------------------\n')
    
    stream.close()

    
