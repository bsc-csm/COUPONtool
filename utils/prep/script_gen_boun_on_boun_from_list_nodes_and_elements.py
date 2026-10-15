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
import numpy as np
import csv
    
#
# Auxiliar functions
def from_array_to_dict(array):
    """
    Input    : array : A 2D-dimensional array
    Output   : A dictionary considering in which the key is the first item of the
               row array
    Example  : I = [[1,2,3],[4,5,6],[7,8,9]] -> O = {1 : [2,3], 4 : [5,6], 7 : [8,9]}
    """
    r = dict()
    for x in array:
        r[int(x[0])] = np.array(x[1:])
    return r

def from_array_to_dict_int(array):
    """
    Input    : array : A 2D-dimensional array
    Output   : A dictionary considering in which the key is the first item of the
               row array
    Example  : I = [[1,2,3],[4,5,6],[7,8,9]] -> O = {1 : [2,3], 4 : [5,6], 7 : [8,9]}
    """
    r = dict()
    for x in array:
        r[int(x[0])] = np.array(x[1:]).astype(int)
    return r

def boundaries_alya_file(fileName, kfl_lelbo, bounElemIden, bset_counter, bsetlist, dconelist):
     """
     Write the boundaries (.bou.dat)
     """
     # Writing
     with open(fileName + ".bou-to-add.dat", "w") as outFile :

        # Loop list of boundary sets
        for bset in bsetlist:
            bset_counter += 1
            print('Boundary set:',bset_counter)
            elementlist = bset[0]
            nodelist    = bset[1]
            buffer = ""
            # Create the element list
            for element in elementlist:
                bounElemIden += 1
                buffer += "   % d" % (bounElemIden)
                # Here we have the element connectivity
                elco = dconelist[element]
                # Nodes
                nodePosi = 0
                connList = []
                for node in elco:
                    nodePosi += 1
                    if node in nodelist:
                        connList.append(nodePosi)
                if len(elco) == 6:
                    #
                    # Wedges
                    #
                    if sum(connList) == 6:
                        buffer += " % d  % d  % d" % (elco[0], elco[2], elco[1] )  # 1 3 2
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    elif (sum(connList) == 15):
                        buffer += " % d  % d  % d" % (elco[3], elco[4], elco[5] )  # 4 5 6
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    elif sum(connList) == 16:
                        buffer += " % d  % d  % d  % d" % (elco[1], elco[2], elco[5], elco[4] )  # 2 3 6 5
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    elif sum(connList) == 14:
                        buffer += " % d  % d  % d  % d" % (elco[0], elco[3], elco[5], elco[2] )  # 1 4 6 3
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    elif sum(connList) == 12:
                        buffer += " % d  % d  % d  % d" % (elco[0], elco[1], elco[4], elco[3] )  # 1 2 5 4
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    else:
                        print('Warning: impossible sum of the connection node reference list in element WEDGE:',element)
                    
                elif len(elco) == 8:
                    #
                    # Hexa
                    #
                    if sum(connList) == 10:
                        buffer += " % d  % d  % d  % d" % (elco[0], elco[3], elco[2], elco[1] )  # 1 4 3 2
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    elif (sum(connList) == 18) and (2 in connList):
                        buffer += " % d  % d  % d  % d" % (elco[1], elco[2], elco[6], elco[5] )  # 2 3 7 6
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    elif (sum(connList) == 26):
                        buffer += " % d  % d  % d  % d" % (elco[4], elco[5], elco[6], elco[7] )  # 5 6 7 8
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    elif (sum(connList) == 18) and (5 in connList):
                        buffer += " % d  % d  % d  % d" % (elco[0], elco[4], elco[7], elco[3] )  # 1 5 8 4
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    elif (sum(connList) == 14):
                        buffer += " % d  % d  % d  % d" % (elco[0], elco[1], elco[5], elco[4] )  # 1 2 6 5
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    elif (sum(connList) == 22):
                        buffer += " % d  % d  % d  % d" % (elco[2], elco[3], elco[7], elco[6] )  # 3 4 8 7
                        # lelbo
                        if kfl_lelbo == 1:
                            buffer += "   % d\n" % (element)
                        else:
                            buffer += "\n"
                    else:
                        print('Warning: impossible sum of the connection node reference list in element HEXA:',element)
                else:
                    print('ERROR: element type not programmed!!!')
    
            outFile.write(buffer)

        del buffer

     return

def fix_alya_file(fileName, bounElemIden, bset_counter, bsetlist):
    """
    Write alya fix file
    """
    # Writing list of orientations
    with open(fileName + '.fix-to-add.dat', "w") as outFile:
        # Heading
        # Loop over abaqus database
        iboun = bounElemIden
        # Loop list of boundary sets
        for bset in bsetlist:
            bset_counter += 1
            print('Boundary set:',bset_counter)
            elementlist = bset[0]
            buffer = ""
            for i in range(len(elementlist)):
                iboun += 1
                buffer += " % d" % (iboun) + " % d" % (bset_counter) + "\n"
            outFile.write(buffer)
        del buffer

    return

def load_lists_elements_and_nodes(feset,fnset):
    
    eset = np.genfromtxt(feset, delimiter=',', names=True)
    nset = np.genfromtxt(fnset, delimiter=',', names=True)
    
    nset = [int(p[0]) for p in nset]
    eset = [int(p[0]) for p in eset]

    nset = sorted(nset)
    eset = sorted(eset)

    return eset,nset

if __name__ == "__main__":
    """
    Main
    """
    print("###########################################")

    #
    # Inputs
    #
    fname  = 'RVE_1x1_1_e11'
    
    fnset1 = 'lpoinX0.txt'
    feset1 = 'lelboX0.txt'
    
    fnset2 = 'lpoinX1.txt'
    feset2 = 'lelboX1.txt'
    
    fnset3 = 'lpoinY0.txt'
    feset3 = 'lelboY0.txt'
    
    fnset4 = 'lpoinY1.txt'
    feset4 = 'lelboY1.txt'
    
    fnset5 = 'lpoinZ0.txt'
    feset5 = 'lelboZ0.txt'
    
    fnset6 = 'lpoinZ1.txt'
    feset6 = 'lelboZ1.txt'
    
    feset_c= 'RVE_1x1_1_e11.ele.dat'
    bcode_ini = 0      # It will create a bcode_ini + 1
    bound_ini = 0      # It will create a bound_ini + 1
    kfl_lelbo = 1
    #
    # Load nodes and elements from boundary sets
    print('Loading files ...')
    eset1,nset1 = load_lists_elements_and_nodes(feset1,fnset1)
    eset2,nset2 = load_lists_elements_and_nodes(feset2,fnset2)
    eset3,nset3 = load_lists_elements_and_nodes(feset3,fnset3)
    eset4,nset4 = load_lists_elements_and_nodes(feset4,fnset4)
    eset5,nset5 = load_lists_elements_and_nodes(feset5,fnset5)
    eset6,nset6 = load_lists_elements_and_nodes(feset6,fnset6)
    #
    #
    bset  = [[eset1,nset1],[eset2,nset2],[eset3,nset3],[eset4,nset4],[eset5,nset5],[eset6,nset6]]
    #
    # Convert to dictionary
    #eset_c  = np.loadtxt(f'{feset_c}')
    #eset_c = np.genfromtxt(feset_c, delimiter=" ", names=True, dtype=int, encoding='utf-8')

    datafile = open(feset_c, 'r')
    datareader = csv.reader(datafile)
    eset_c = []
    for row in datareader:
        # I split the input string based on the comma separator, and cast every elements into a float
        eset_c.append( [int(elem) for elem in row[0].split(" ") ] )
    desetc = from_array_to_dict_int(eset_c)
    #
    # Generate fixity boundary Alya file
    print('Generating Alya boundaries file ...')
    boundaries_alya_file(fname, kfl_lelbo, bound_ini, bcode_ini, bset, desetc)
    print('Generating Alya boundaries fixity file ...')
    fix_alya_file(fname, bound_ini, bcode_ini, bset)
