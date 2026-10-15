/*

Purpose: Flat-panel
Author: G. Guillamet
Standard:
Date: December 2023
Last revision: October 2026

Inputs:
W	- Width 
L	- Length 

Mesh:
lc_# 	- Characteristic Length of Edge/Point

*/

// - - - - - - - - - - - - - - - - - - - - - - -
// Inputs
// - - - - - - - - - - - - - - - - - - - - - - -

// Geometry and Mesh element size
Include "inputs_geo.txt";
Include "inputs_msh.txt";

// Mesh
lc  =  le;     // Global element size (xy)              
nep =  1;      // number of elements in z 

eps = 1e-6;

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

// Define points
p01 = newp; Point(p01) = {       -L/2.,    -W/2., 0.0, lc};
p02 = newp; Point(p02) = {        L/2.,    -W/2., 0.0, lc};
p03 = newp; Point(p03) = {        L/2.,     W/2., 0.0, lc};
p04 = newp; Point(p04) = {       -L/2.,     W/2., 0.0, lc};

// Lines
l01 = newl; Line(l01) = {p01,p02};
l02 = newl; Line(l02) = {p02,p03};
l03 = newl; Line(l03) = {p03,p04};
l04 = newl; Line(l04) = {p04,p01};
// Line loops
ll01 =newcl; Curve Loop(ll01) = {l01,l02,l03,l04};
// Plane surfaces
s01=news; Plane Surface(s01) = {ll01};
allSurf[] = {s01};

// -------------------------------------------------
// Extrude layup and save layers
// -------------------------------------------------

ply_all = {};
int_all = {};

iply = 0;
icoh = 0;
For i In {0:nlay-1}

  Printf("i = %g", i);
  // Cohesive layers alyways contain one element through the thickness
  nelay = nep;
  If (coh[i] == 1)
    icoh = icoh + 1;
    nelay = 1;
  Else
    iply = iply + 1;
  EndIf
  // Extrude every in-plane partition
  nextSurf[] = {};
  plyVolumes[] = {};
 
  For j In {0:#allSurf[]-1}
    ext[] = Extrude {0, 0, tp[i]} {Surface{allSurf[j]};Layers{nelay};Recombine;};
    nextSurf[] += {ext[0]};
    plyVolumes[] += {ext[1]};
  EndFor    
  If (coh[i] == 1)
    Physical Volume(Sprintf("INT%02g", icoh)) = {plyVolumes[]};
    int_all += {plyVolumes[]};
  ElseIf (coh[i] == 0)
    Physical Volume(Sprintf("LAY%02g", iply)) = {plyVolumes[]};
    ply_all += {plyVolumes[]};
  Else
    Error(Sprintf("Unsupported ply angle sq[%g] = %g",i, sq[i]));
  EndIf
  // The upper surfaces become the starting surfaces
  // for the following ply
  allSurf[] = nextSurf[];

EndFor

plateThickness = 0.0;
For i In {0:nlay-1}
  plateThickness += tp[i];
EndFor
Printf("Plate thickness = %g", plateThickness);

// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -

// Get surfaces
xLeft[] = Surface In BoundingBox{
-L/2.-eps, -W/2.-eps, -eps,
-L/2.+eps,  W/2.+eps, +eps+plateThickness
};
xRight[] = Surface In BoundingBox{
 L/2.-eps, -W/2.-eps, -eps,
 L/2.+eps,  W/2.+eps, +eps+plateThickness
};
Physical Surface("BC_XLEFT") = {xLeft[]};
Physical Surface("BC_XRIGH") = {xRight[]};
Physical Surface("BC_BOTTO") = {s01};

// - - - - - - - - - - - - - - - - - - - - - - -
// Structured Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

Transfinite Surface {s01};
Recombine Surface "*";

Mesh.MshFileVersion = 2.2;