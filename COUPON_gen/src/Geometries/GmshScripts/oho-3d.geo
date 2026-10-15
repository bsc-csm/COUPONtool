/*

Purpose: Open-hole geometry
Author: G. Guillamet
Standard:
Date: December 2023
Last revision: August 2026

Inputs:
W	- Width 
L	- Length 
R       - Radius hole

Mesh:
lc_# 	- Characteristic Length of Edge/Point

*/

// - - - - - - - - - - - - - - - - - - - - - - -
// Inputs
// - - - - - - - - - - - - - - - - - - - - - - -

// Geometry and Mesh element size
Include "inputs_geo.txt";
Include "inputs_msh.txt";

// - - - - - - - - - - - - - - - - - - - - - - -
// Pre-calculations and fixed parameters
// - - - - - - - - - - - - - - - - - - - - - - -

// Geometry
Yc = Sqrt(R^2-(le/2.)^2);

// Mesh
lc  =  le;     // Global element size (xy)              
nep =  1;      // number of elements in z 

eps = 1e-6;

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

// Define points
p01 = newp; Point(p01) = {       -L/2.,    -W/2., 0.0, lc};
p02 = newp; Point(p02) = {      -le/2.,    -W/2., 0.0, lc};
p03 = newp; Point(p03) = {       le/2.,    -W/2., 0.0, lc};
p04 = newp; Point(p04) = {        L/2.,    -W/2., 0.0, lc};
p05 = newp; Point(p05) = {        L/2.,       0., 0.0, lc};
p06 = newp; Point(p06) = {        L/2.,     W/2., 0.0, lc};
p07 = newp; Point(p07) = {       le/2.,     W/2., 0.0, lc};
p08 = newp; Point(p08) = {      -le/2.,     W/2., 0.0, lc};
p09 = newp; Point(p09) = {       -L/2.,     W/2., 0.0, lc};
p10 = newp; Point(p10) = {       -L/2.,       0., 0.0, lc};
p11 = newp; Point(p11) = {          0.,       0., 0.0, lc};
p12 = newp; Point(p12) = {      -le/2.,      -Yc, 0.0, lc};
p13 = newp; Point(p13) = {       le/2.,      -Yc, 0.0, lc};
p14 = newp; Point(p14) = {           R,       0., 0.0, lc};
p15 = newp; Point(p15) = {       le/2.,       Yc, 0.0, lc};
p16 = newp; Point(p16) = {      -le/2.,       Yc, 0.0, lc};
p17 = newp; Point(p17) = {          -R,       0., 0.0, lc};

// Coupon exterior lines
l01 = newl; Line(l01) = {p01,p02};
l02 = newl; Line(l02) = {p02,p03};
l03 = newl; Line(l03) = {p04,p03};
l04 = newl; Line(l04) = {p05,p04};
l05 = newl; Line(l05) = {p05,p06};
l06 = newl; Line(l06) = {p06,p07};
l07 = newl; Line(l07) = {p07,p08};
l08 = newl; Line(l08) = {p09,p08};
l09 = newl; Line(l09) = {p10,p09};
l10 = newl; Line(l10) = {p10,p01};
l11 = newl; Line(l11) = {p02,p12};
l12 = newl; Line(l12) = {p03,p13};
l13 = newl; Line(l13) = {p14,p05};
l14 = newl; Line(l14) = {p07,p15};
l15 = newl; Line(l15) = {p08,p16};
l16 = newl; Line(l16) = {p17,p10};
l17 = newl; Circle(l17) = {p15,p11,p14};
l18 = newl; Circle(l18) = {p16,p11,p15};
l19 = newl; Circle(l19) = {p16,p11,p17};
l20 = newl; Circle(l20) = {p12,p11,p17};
l21 = newl; Circle(l21) = {p13,p11,p12};
l22 = newl; Circle(l22) = {p13,p11,p14};

ll01=newcl; Curve Loop(ll01) = {l10, l01, l11, l20, l16};
ll02=newcl; Curve Loop(ll02) = {l02, l12, l21, -l11};
ll03=newcl; Curve Loop(ll03) = {l04, l03, l12, l22, l13};
ll04=newcl; Curve Loop(ll04) = {l05, l06, l14, l17, l13};
ll05=newcl; Curve Loop(ll05) = {l07, l15, l18, -l14};
ll06=newcl; Curve Loop(ll06) = {l09,  l08, l15, l19, l16};

// Plane surfaces
s01=news; Plane Surface(s01) = {ll01};
s02=news; Plane Surface(s02) = {ll02};
s03=news; Plane Surface(s03) = {ll03};
s04=news; Plane Surface(s04) = {ll04};
s05=news; Plane Surface(s05) = {ll05};
s06=news; Plane Surface(s06) = {ll06};

allSurf[] = {s01:s06};

// -------------------------------------------------
// Extrude layup and save layers
// -------------------------------------------------

// Extrude plies and save boundaries
/* numv[]      contains in the following order:
   numv[0]   = surfaceNumber of opposing Plane
   numv[1]   = volumeNumber of extruded Volume
   numv[...] = surfaceNumber of surrounding surfaces in the same
               order as in Line Loop
*/

ply_all_dama = {};
int_all_dama = {};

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
    Physical Volume(Sprintf("INT%02gD", icoh)) = {plyVolumes[]};
    int_all_dama += {plyVolumes[]};
  ElseIf (coh[i] == 0)
    Physical Volume(Sprintf("LAY%02gD", iply)) = {plyVolumes[]};
    ply_all_dama += {plyVolumes[]};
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

// Get fixed surfaces
fixedSurf[] = Surface In BoundingBox{
-L/2.-eps, -W/2.-eps, -eps,
-L/2.+eps,  W/2.+eps, +eps+plateThickness
};
displSurf[] = Surface In BoundingBox{
 L/2.-eps, -W/2.-eps, -eps,
 L/2.+eps,  W/2.+eps, +eps+plateThickness
};

Physical Surface("BC_FIXED") = {fixedSurf[]};
Physical Surface("BC_DISPL") = {displSurf[]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

Mesh.CharacteristicLengthMin = le;
Mesh.CharacteristicLengthMax = le;
Mesh.ElementOrder = 1;

Transfinite Surface {s02,s05};
Recombine Surface {s02,s05};
Transfinite Curve {l02,l07,l18,l21} = 2; // 1-element at specimen cross-section

Mesh.Algorithm = 8;                 // Frontal-Delaunay for quads 
Mesh.RecombinationAlgorithm = 3;    // Blossom full-quad recombination
Mesh.RecombineAll = 1;
Mesh.RecombineOptimizeTopology = 5;
Mesh.Smoothing = 10;
Recombine Surface "*";

Mesh 3;
Mesh.MshFileVersion = 2.2;