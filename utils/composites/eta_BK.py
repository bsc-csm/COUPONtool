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
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize

def error_function(eta, data, GIc, GIIc):
    error = 0
    for i in range(data.shape[0]):
        error += (GIc + (GIIc - GIc) * data[i, 0] ** eta - data[i, 1]) ** 2
    return error

def etaBK_value(GIc, GIIc, G25c, G50c, G75c):
    data = np.array([[0.25, G25c],
                     [0.5,  G50c],
                     [0.75, G75c]])
    # Minimize function
    initial_guess = 0.5  # Initial guess for eta
    result = minimize(error_function, initial_guess, args=(data,GIc,GIIc))
    eta_solution = result.x[0]

    return eta_solution

def plot_mix_mode(data, GIc, GIIc, eta_solution, mixed_mode_values):

    plt.figure()
    plt.plot(data[:, 0], data[:, 1], 'ok', markersize=5)
    plt.plot([0, 1], [GIc, GIIc], 'ok', markersize=5)
    plt.xlabel('Mixed mode')
    plt.ylabel('G_c (J/m^2)')
    plt.xlim([0, 1])
    plt.text(0.1, GIIc/2., rf'$\eta$ = {eta_solution:.2f}')
    plt.plot(mixed_mode_values, Gc, '-k')
    plt.show()

if __name__ == '__main__':
    
    GIc  = 0.80288
    GIIc = 1.38150

    G25c = 0.8644
    G50c = 0.82081
    G75c = 1.06727

    data = np.array([[0.25, G25c],
                     [0.5,  G50c],
                     [0.75, G75c]])
    
    eta_solution = etaBK_value(GIc, GIIc, G25c, G50c, G75c)

    print("Optimized eta:", eta_solution)
        
    mixed_mode_values = np.linspace(0, 1, 100)
    Gc = GIc + (GIIc - GIc) * mixed_mode_values ** eta_solution

    plot_mix_mode(data, GIc, GIIc, eta_solution, mixed_mode_values)
