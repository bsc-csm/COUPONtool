Mesh.MshFileVersion = 2.2;
/*

Purpose: Single Lap Shear- 3d
Author: G. Guillamet
Date: October 2025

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
//SetFactory("OpenCASCADE"); // safe; remove if you prefer built-in

// Geometry and Mesh element size
//Include "inputs_geo.txt";
//Include "inputs_msh.txt";

// Geometry
L    = 187.5;   // mm
Ta   = 2.2;     // mm
Tb   = 2.9;     // mm
L1   = 37.5;    // mm
L2   = 100.0;   // mm
W    = 25.0;    // mm
tcoh = 1.0e-4;  // mm
a0   = 12.5;    // mm

tply = 0.18125;
nply = 16;
sq  = {0.,45.,90.,-45.,0.,45.,90.,-45.,-45.,90.,45.,0.,-45.,90.,45.,0.};

// Mesh
lc_S   =  1.0;     // 
ne_a   =    5;     // 
ne_b   =    1;     //
le     =   0.5;
lea    =   0.3;

nnW    = Ceil(W/le);   // Number of Nodes center region
nnLcoh = Ceil(a0/lea); // Number of Nodes center region

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -
/* numv[]      contains in the following order:
   numv[0]   = surfaceNumber of opposing Plane
   numv[1]   = volumeNumber of extruded Volume
   numv[...] = surfaceNumber of surrounding surfaces in the same order as in Line Loop */

lc=lc_S;

// Define points (base bottom arm)
p01 = newp; Point(p01) = {  0.,      0., 0., lc};
p02 = newp; Point(p02) = {  L1,      0., 0., lc};
p03 = newp; Point(p03) = {  L1,      W,  0., lc};
p04 = newp; Point(p04) = {  0.,      W,  0., lc};
p05 = newp; Point(p05) = {  L-L2,    0., 0., lc};
p06 = newp; Point(p06) = {  L-L2+a0, 0., 0., lc};
p07 = newp; Point(p07) = {  L-L1,    0., 0., lc};
p08 = newp; Point(p08) = {  L,       0., 0., lc};
p09 = newp; Point(p09) = {  L,       W,  0., lc};
p10 = newp; Point(p10) = {  L-L1,    W,  0., lc};
p11 = newp; Point(p11) = {  L-L2+a0, W,  0., lc};
p12 = newp; Point(p12) = {  L-L2,    W,  0., lc};


// Define lines (base bottom arm)
l01 = newl; Line(l01) = {p01,p02}; // Bot arm
l02 = newl; Line(l02) = {p02,p03};
l03 = newl; Line(l03) = {p03,p04};
l04 = newl; Line(l04) = {p04,p01};

l05 = newl; Line(l05) = {p05,p06};
l06 = newl; Line(l06) = {p06,p11};
l07 = newl; Line(l07) = {p11,p12};
l08 = newl; Line(l08) = {p12,p05};
l09 = newl; Line(l09) = {p06,p07};
l10 = newl; Line(l10) = {p07,p10};
l11 = newl; Line(l11) = {p10,p11};
l13 = newl; Line(l13) = {p07,p08};
l14 = newl; Line(l14) = {p08,p09};
l15 = newl; Line(l15) = {p09,p10};

// Line loop (base bottom arm)
ll01=newll; Line Loop(ll01) = {l01,l02,l03, l04};
ll02=newll; Line Loop(ll02) = {l05,l06,l07, l08};
ll03=newll; Line Loop(ll03) = {l09,l10,l11,-l06};
ll04=newll; Line Loop(ll04) = {l13,l14,l15,-l10};

// Base surface (base bottom arm)
s01=news; Plane Surface(s01) = {ll01};
s02=news; Plane Surface(s02) = {ll02};
s03=news; Plane Surface(s03) = {ll03};
s04=news; Plane Surface(s04) = {ll04};

//Printf("DEBUG s02=%g", s02);

// Bottom arm (Metal)
numv1[] = Extrude {0.,0.,Ta} {Surface{s01}; Layers{ne_a}; Recombine;};
numv2[] = Extrude {0.,0.,Ta} {Surface{s02}; Layers{ne_a}; Recombine;};
numv3[] = Extrude {0.,0.,Ta} {Surface{s03}; Layers{ne_a}; Recombine;};
numv4[] = Extrude {0.,0.,Ta} {Surface{s04}; Layers{ne_a}; Recombine;};

numv5[] = Extrude {0.,0.,tcoh} {Surface{numv2[0]}; Layers{1}; Recombine;}; // cohesive

// Top arm (CFRP)
l16  = newl; Line(l16) = {14,45};
l17  = newl; Line(l17) = {54,18};
ll05 = newll; Line Loop(ll05) = {l16,-115,l17,-25};
s05  = news; Plane Surface(s05) = {ll05};

bulk00 = {}; bulk45 = {}; bulk45n = {}; bulk90 = {}; 
bc_fixside = {}; bc_loaside = {};
bc_fixside += {numv1[5]};
bc_loaside += {numv4[3]};
For i In {0:(nply-1)}
  If (i == 0)
    numv6[] = Extrude {0.,0.,tply+tcoh} {Surface{numv1[0]}; Layers{ne_b}; Recombine;};
    numv7[] = Extrude {0.,0.,tply+tcoh} {Surface{numv5[0]}; Layers{ne_b}; Recombine;};
    numv8[] = Extrude {0.,0.,tply+tcoh} {Surface{numv4[0]}; Layers{ne_b}; Recombine;};
    numv9[] = Extrude {0.,0.,tply+tcoh} {Surface{s05};      Layers{ne_b}; Recombine;};
  Else
    numv6[] = Extrude {0.,0.,tply+tcoh} {Surface{numv6[0]}; Layers{ne_b}; Recombine;};
    numv7[] = Extrude {0.,0.,tply+tcoh} {Surface{numv7[0]}; Layers{ne_b}; Recombine;};
    numv8[] = Extrude {0.,0.,tply+tcoh} {Surface{numv8[0]}; Layers{ne_b}; Recombine;};
    numv9[] = Extrude {0.,0.,tply+tcoh} {Surface{numv9[0]}; Layers{ne_b}; Recombine;};
  EndIf
  // Save volumes
  If ( sq[i] == 0 )   // 0 deg plies
    bulk00 += {numv6[1],numv7[1],numv8[1],numv9[1]};
  ElseIf (sq[i] == 45 )   // 45 deg plies
    bulk45 += {numv6[1],numv7[1],numv8[1],numv9[1]};
  ElseIf (sq[i] == 90 )   // 90deg plies 
    bulk90 += {numv6[1],numv7[1],numv8[1],numv9[1]};
  ElseIf (sq[i] == -45 )  // -45deg plies
    bulk45n += {numv6[1],numv7[1],numv8[1],numv9[1]};
  EndIf
  // Save BCs
  bc_fixside += {numv6[5]};
  bc_loaside += {numv8[3]};
EndFor


// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Surface("BCBOU_FIXARM_BOT")   = {s01};
Physical Surface("BCBOU_FIXARM_TOP")   = {numv6[0]};
Physical Surface("BCBOU_FIXARM_SIDE")  = {bc_fixside[]};
Physical Surface("BCBOU_LOADARM_BOT")  = {s04};
Physical Surface("BCBOU_LOADARM_TOP")  = {numv8[0]};
Physical Surface("BCBOU_LOADARM_SIDE") = {bc_loaside[]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Material Codes
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Volume("MATER_MAT1")   = {numv1[1],numv2[1],numv3[1],numv4[1]};
Physical Volume("MATER_COHE")   = {numv5[1]};
Physical Volume("MATER_PLY00")  = {bulk00[]}; // Bulk
Physical Volume("MATER_PLY-45") = {bulk45n[]};
Physical Volume("MATER_PLY45")  = {bulk45[]};
Physical Volume("MATER_PLY90")  = {bulk90[]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Structured Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

Transfinite Surface {s01,s02,s03,s04,s05};
Transfinite Line {117,118,122,126} = 1; // Force one element thickness cohesive
//Transfinite Line {l02,l04,l06,l08,l10,l13} = nnW+1;
Transfinite Line {l05,l07} = nnLcoh+1;
Recombine Surface "*";