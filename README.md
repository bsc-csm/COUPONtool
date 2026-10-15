<div align="center">
  <picture>
    <source
      media="(prefers-color-scheme: dark)"
      srcset="img/logo-COUPONtool-white.svg">
    <source
      media="(prefers-color-scheme: light)"
      srcset="img/logo-COUPONtool.svg">
    <img
      src="img/logo-COUPONtool.svg"
      alt="COUPONtool"
      height="40">
  </picture>
  <picture>
    <source
      media="(prefers-color-scheme: dark)"
      srcset="img/logo-BSC-white.svg">
    <source
      media="(prefers-color-scheme: light)"
      srcset="img/logo-BSC-blue.svg">
    <img
      src="img/logo-BSC-blue.svg"
      alt="Barcelona Supercomputing Center"
      height="80">
  </picture>
</div>

# COUPONtool

## Description

COUPONtool is a high-performance automated modeling package to generate high-fidelity finite element (FE) models for coupon-level tests such as unnotched, open-hole, impact, etc. Its primary finite element solver for high-fidelity structural mechanics simulations is [Alya Multiphysics](https://www.bsc.es/research-development/research-areas/engineering-simulations/alya-high-performance-computational), designed for large-scale, high-performance computing. COUPONtool is optimized for generating large-scale synthetic datasets, facilitating the deployment of advanced AI-based surrogate models and enabling Uncertainty Quantification Analysis (UQA) when used with the [PyCOMPSs](https://pypi.org/project/pycompss/) parallel computing framework.

## Key Features

  * Advanced Failure Analysis: Simulate realistic composite damage and failure using cohesive elements and contact interactions.
  * Custom Composite Layups: Quickly define and configure stacking sequences for different laminate designs.
  * Fast Meshing: Automatically create global and locally refined meshes optimized for coupon geometries.
  * Multiple Test Configurations: Generate models for unnotched, open-hole, and low-velocity impact tests.
  * Alya-Ready in Seconds: Turn your test parameters into complete Alya input files through a fast, intuitive workflow.

## Synthetic Data Generation

For synthetic data generation the COUPONtool can be orchestrated by PyCOMPSs parallel framework. The use of PyCOMPSs allow to perform large-scale Design of Experiments (DoE) when is executed in HPC environments.

## COUPONtool modules

The COUPONtool has four main modules:

  * `COUPON_gen`: It contains parametric files using Gmsh scripting (`.geo`) which are able to generate different geometries.
  * `COUPON_mesher`: It uses [Gmsh](https://gmsh.info) as 2-d and 3-d finite element mesh generator with built-in pre processing capabilities.
  * `COUPON_solver`: It configures the required input files for solving the structural mechanics problem using Alya.
  
`COUPON_gen` main features:
- Only `.geo` files (from Gmsh) are supported.

`COUPON_mesher` main features (Gmsh):
- 3-d mesh with linear hexahedron elements.
- Option to generate finite-thickness cohesive elements between fibers and the matrix.

`COUPON_solver` main features (Alya multiphysics):
- Sequential (`ASCII`) format or parallel I/O (`MPIO`).
- Parallel mesh partitioning.
- Iterative solvers for symmetric and unsymmetric matrices.

## Pre-requisites

*Step 1:* Install Python3.0
- Download [Python](https://www.python.org).
- After its installation, open Terminal (macOS) or Command prompt (Windows) and go to the root of the folder and type the following command:

```
python -m pip install -r requirements.txt
```

*Step 2:* Install Gmsh
- Download [Gmsh](https://gmsh.info)  software. 
- Double-click the downloaded file and follow the installation wizard to finish the installation.
- Add this in your `PATH`:
```
export PATH=`gmsh_path:$PATH
```

## General Usage
The repository contains a main file named as `COUPONtool.py` which loads a YAML file containing all the user inputs necessary for the generation of the finite-element model. To commands to run are the following:


```
python3 COUPONtool.py --exp-file=./examples/job_name.yaml
```

## Extended capabilities

An extended version of COUPONtool, maintained privately at BSC, provides additional capabilities beyond this open-source release. For enquiries about these features and potential collaboration, please contact gerard.guillamet@bsc.es.