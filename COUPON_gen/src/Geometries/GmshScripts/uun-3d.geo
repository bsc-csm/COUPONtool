Mesh.MshFileVersion = 2.2;
/*

Purpose: Simple geometry
Author: G. Guillamet
Date: December 2026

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

// - - - - - - - - - - - - - - - - - - - - - - -
// Pre-calculations and fixed parameters
// - - - - - - - - - - - - - - - - - - - - - - -

// Mesh
lc  =  le;     // Global element size (xy)              
nep =  1;      // number of elements in z 
nnW = Ceil(W/2./le)+1;
nnL = Ceil(L/2./le)+1;

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

// Define points
p01 = newp; Point(p01) = {          0.,       0., 0.0, lc}; 
p02 = newp; Point(p02) = {           L,       0., 0.0, lc};
p03 = newp; Point(p03) = {           L,        W, 0.0, lc};
p04 = newp; Point(p04) = {          0.,        W, 0.0, lc};

// Coupon exterior lines
l01 = newl; Line(l01) = {p01,p02};
l02 = newl; Line(l02) = {p02,p03};
l03 = newl; Line(l03) = {p03,p04};
l04 = newl; Line(l04) = {p04,p01};

// Outer 
ll01=newcl; Curve Loop(ll01) = {l01,l02,l03,l04};

// Plane surfaces
s01=news; Plane Surface(s01) = {ll01};

bulk00 = {}; bulk45 = {};  bulk45n = {};
bulk90 = {};
bc_fix = {}; 
bc_dis = {};
// Extrude plies and save boundaries
/* numv[]      contains in the following order:
   numv[0]   = surfaceNumber of opposing Plane
   numv[1]   = volumeNumber of extruded Volume
   numv[...] = surfaceNumber of surrounding surfaces in the same
               order as in Line Loop
*/
For i In {0:(nlay-1)}
  // Set number of elements in thickness direction (only 1 for cohesive elements)
  nelay = nep;
  If (i==0)                     // First ply
    numv1[] = Extrude {0,0,tp[i]} {Surface{s01}; Layers{nelay}; Recombine;};
  Else                          // Remaining plies
    numv1[] = Extrude {0,0,tp[i]} {Surface{numv1[0]}; Layers{nelay}; Recombine;};
  EndIf
  // Save Volumes
  If (    sq[i] ==   0 )  //   0 deg plies 
      bulk00  += {numv1[1]};
  ElseIf (sq[i] ==  45 )  //  45 deg plies  
      bulk45  += {numv1[1]};
  ElseIf (sq[i] == -45 )  // -45 deg plies  
      bulk45n += {numv1[1]};
  ElseIf (sq[i] ==  90 )  //  90 deg plies  
      bulk90  += {numv1[1]};
  EndIf
  // Save BCs
  bc_fix += {numv1[5]};
  bc_dis += {numv1[3]};
EndFor

// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Surface("BCBOU_FIXED") = {bc_fix[]};
Physical Surface("BCBOU_DISPL") = {bc_dis[]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Material Codes
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Volume("MATER_PLY00")  = {bulk00[]};  // Bulk
Physical Volume("MATER_PLY-45") = {bulk45n[]};
Physical Volume("MATER_PLY45")  = {bulk45[]};
Physical Volume("MATER_PLY90")  = {bulk90[]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

Transfinite Line {l04,l02} = nnW;
Transfinite Line {l01,l03} = nnL;
Transfinite Surface{s01};
Recombine Surface "*";
Mesh.CharacteristicLengthMin = le;