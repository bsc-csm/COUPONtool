Mesh.MshFileVersion = 2.2;
/*

Purpose: Double Cantiliver Beam - 3d
Author: G. Guillamet
Date: January 2018

Inputs:
L	- Length
T	- Thickness
W	- Width
tc      - Thickness cohesive element
a0      - Initial crack length

Mesh:
lc_# 	- Characteristic Length of Edge/Point
nnXa    - Number of Nodes in X initial crack region
nnXc    - Number of Nodes in X cohesive region
nnYa    - Number of Nodes in Y for each arm
nnZ     - Number of Nodes in Z or width direction

*/

// - - - - - - - - - - - - - - - - - - - - - - -
// Inputs
// - - - - - - - - - - - - - - - - - - - - - - -

// Geometry and Mesh element size
Include "inputs_geo.txt";
Include "inputs_msh.txt";

// Geometry
//L    = 30.000;    // mm
//T    =   1.50;    // mm
//W    =    6.0;    // mm
//tcoh   = 1.0e-4;    // mm
//a0   =    9.0;    // mm


// Mesh
//lc_S   =  0.3;     // element size = 1
//nep    =    3;     // number of nodes thickness each arm

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -
/* numv[]      contains in the following order:
   numv[0]   = surfaceNumber of opposing Plane
   numv[1]   = volumeNumber of extruded Volume
   numv[...] = surfaceNumber of surrounding surfaces in the same order as in Line Loop */

lc=lc_S;

// Define points (base bottom arm)
p01 = newp; Point(p01) = {  0.,   0., -T/2., lc};
p02 = newp; Point(p02) = {  a0,   0., -T/2., lc};
p03 = newp; Point(p03) = {  a0,    W, -T/2., lc};
p04 = newp; Point(p04) = {  0.,    W, -T/2., lc};
p05 = newp; Point(p05) = {   L,   0., -T/2., lc};
p06 = newp; Point(p06) = {   L,    W, -T/2., lc};

// Define lines (base bottom arm)
l01 = newl; Line(l01) = {p01,p02}; // Bot arm
l02 = newl; Line(l02) = {p02,p03};
l03 = newl; Line(l03) = {p03,p04};
l04 = newl; Line(l04) = {p04,p01};
l05 = newl; Line(l05) = {p02,p05};
l06 = newl; Line(l06) = {p05,p06};
l07 = newl; Line(l07) = {p06,p03};

// Line loop (base bottom arm)
ll01=newll; Line Loop(ll01) = {l01:l04};
ll02=newll; Line Loop(ll02) = {l05,l06,l07,-l02};

// Base surface (base bottom arm)
s01=news; Plane Surface(s01) = {ll01};
s02=news; Plane Surface(s02) = {ll02};

// Extrude bottom arm
numv1[] = Extrude {0.,0.,T/2.} {Surface{s01}; Layers{nep}; Recombine;};
numv2[] = Extrude {0.,0.,T/2.} {Surface{s02}; Layers{nep}; Recombine;};

// Extrude cohesive
numv3[] = Extrude {0.,0.,tcoh} {Surface{numv2[0]}; Layers{1}; Recombine;};

// Create new points for the base top arm
p09 = newp; Point(p09) = { 0., 0., tcoh, lc};
p10 = newp; Point(p10) = { 0.,  W, tcoh, lc};

// Create new lines for the base top arm
l13 = newl; Line(l13) = {32,p10};
l14 = newl; Line(l14) = {p10,p09};
l15 = newl; Line(l15) = {p09,23};

// Create line loop and new surface for the base top arm
ll04=newll; Line Loop(ll04) = {l13,l14,l15,-60};
s04=news; Plane Surface(s04) = {ll04}; // Top arm

// Extrude top arm
numv4[] = Extrude {0,0,T/2} {Surface{s04}; Layers{nep}; Recombine;};
numv5[] = Extrude {0,0,T/2} {Surface{numv3[0]}; Layers{nep}; Recombine;};


// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Surface("BCBOU_BOTARM_FRONT")  = {numv1[5]};
Physical Surface("BCBOU_BOTARM_BOTTOM") = {s01};
Physical Surface("BCBOU_TOPARM_FRONT")  = {numv4[3]};
Physical Surface("BCBOU_TOPARM_TOP")    = {numv4[0]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Material Codes
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Volume("MATER_BULK") = {numv1[1],numv2[1],numv4[1],numv5[1]};
Physical Volume("MATER_COHE") = {numv3[1]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Structured Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

Transfinite Line {62,63,67,71} = 1; // Force one element thickness cohesive
Transfinite Surface {s01,s02,s04};
Recombine Surface "*";
