Mesh.MshFileVersion = 2.2;
/*

Purpose: Open-hole geometry with elastic-damage regions (symm)
Author: G. Guillamet
Date: March 2026

Inputs:
W	- Width 
L	- Length 
R       - Radius hole
a       - Elastic region width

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
nlay = nply + nint; 

// Mesh
lc  =  le*2;     // Global element size (xy)              
nnW = Ceil(W/2./le)+1;
nnL = Ceil(L/2./le)+1;
nnCL= Ceil(L/2.-3.1416/2.*R);
nnCW= Ceil(W/2.-3.1416/2.*R);

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

// Define points
p01 = newp; Point(p01) = {       -L/2.,    -W/2., 0.0, lc}; 
p02 = newp; Point(p02) = {          0.,    -W/2., 0.0, lc};
p03 = newp; Point(p03) = {        L/2.,    -W/2., 0.0, lc};
p04 = newp; Point(p04) = {        L/2.,      0.0, 0.0, lc};
p05 = newp; Point(p05) = {        L/2.,     W/2., 0.0, lc};
p06 = newp; Point(p06) = {          0.,     W/2., 0.0, lc};
p07 = newp; Point(p07) = {       -L/2.,     W/2., 0.0, lc};
p08 = newp; Point(p08) = {       -L/2.,      0.0, 0.0, lc};
p09 = newp; Point(p09) = {         0.0,      0.0, 0.0, lc};
p10 = newp; Point(p10) = {         0.0,       -R, 0.0, lc};
p11 = newp; Point(p11) = {           R,      0.0, 0.0, lc};
p12 = newp; Point(p12) = {         0.0,        R, 0.0, lc};
p13 = newp; Point(p13) = {          -R,      0.0, 0.0, lc};
p14 = newp; Point(p14) = {     -L/2.+a,     -W/2., 0.0, lc};
p15 = newp; Point(p15) = {      L/2.-a,     -W/2., 0.0, lc};
p16 = newp; Point(p16) = {      L/2.-a,        0., 0.0, lc};
p17 = newp; Point(p17) = {      L/2.-a,      W/2., 0.0, lc};
p18 = newp; Point(p18) = {     -L/2.+a,      W/2., 0.0, lc};
p19 = newp; Point(p19) = {     -L/2.+a,        0., 0.0, lc};
p20 = newp; Point(p20) = {         0.0,     -R-le, 0.0, lc};
p21 = newp; Point(p21) = {        R+le,       0.0, 0.0, lc};
p22 = newp; Point(p22) = {         0.0,      R+le, 0.0, lc};
p23 = newp; Point(p23) = {       -R-le,       0.0, 0.0, lc};


// Coupon exterior lines
l01 = newl; Line(l01) = {p01,p14};
l02 = newl; Line(l02) = {p14,p02};
l03 = newl; Line(l03) = {p02,p15};
l04 = newl; Line(l04) = {p15,p03};
l05 = newl; Line(l05) = {p03,p04};
l06 = newl; Line(l06) = {p04,p05};
l07 = newl; Line(l07) = {p05,p17};
l08 = newl; Line(l08) = {p17,p06};
l09 = newl; Line(l09) = {p06,p18};
l10 = newl; Line(l10) = {p18,p07};
l11 = newl; Line(l11) = {p07,p08};
l12 = newl; Line(l12) = {p08,p01};
l13 = newl; Circle(l13) = {p11,p09,p12};
l14 = newl; Circle(l14) = {p12,p09,p13};
l15 = newl; Circle(l15) = {p13,p09,p10};
l16 = newl; Circle(l16) = {p10,p09,p11};
l17 = newl; Circle(l17) = {p21,p09,p22};
l18 = newl; Circle(l18) = {p22,p09,p23};
l19 = newl; Circle(l19) = {p23,p09,p20};
l20 = newl; Circle(l20) = {p20,p09,p21};
l21 = newl; Line(l21) = {p14,p19};
l22 = newl; Line(l22) = {p19,p18};
l23 = newl; Line(l23) = {p02,p20};
l24 = newl; Line(l24) = {p20,p10};
l25 = newl; Line(l25) = {p12,p22};
l26 = newl; Line(l26) = {p22,p06};
l27 = newl; Line(l27) = {p15,p16};
l28 = newl; Line(l28) = {p16,p17};
l29 = newl; Line(l29) = {p08,p19};
l30 = newl; Line(l30) = {p19,p23};
l31 = newl; Line(l31) = {p23,p13};
l32 = newl; Line(l32) = {p11,p21};
l33 = newl; Line(l33) = {p21,p16};
l34 = newl; Line(l34) = {p16,p04};

// Elastic regions
ll01=newcl; Curve Loop(ll01) = {l01,l21,-l29,l12};
ll02=newcl; Curve Loop(ll02) = {l29,l22,l10,l11};
ll03=newcl; Curve Loop(ll03) = {l04,l05,-l34,-l27};
ll04=newcl; Curve Loop(ll04) = {l34,l06,l07,-l28};
// Damage regions
ll05=newcl; Curve Loop(ll05) = {l02,l23,-l19,-l30,-l21};
ll06=newcl; Curve Loop(ll06) = {l03,l27,-l33,-l20,-l23};
ll07=newcl; Curve Loop(ll07) = {l33,l28,l08,-l26,-l17};
ll08=newcl; Curve Loop(ll08) = {l30,-l18,l26,l09,-l22};
// Damage regions - hole
ll09=newcl; Curve Loop(ll09) = {l20,-l32,-l16,-l24};
ll10=newcl; Curve Loop(ll10) = {l32,l17,-l25,-l13};
ll11=newcl; Curve Loop(ll11) = {l25,l18,l31,-l14};
ll12=newcl; Curve Loop(ll12) = {l24,-l15,-l31,l19};

// Plane surfaces
// Outer window frame
s01=news; Plane Surface(s01) = {ll01};
s02=news; Plane Surface(s02) = {ll02};
s03=news; Plane Surface(s03) = {ll03};
s04=news; Plane Surface(s04) = {ll04};
s05=news; Plane Surface(s05) = {ll05};
s06=news; Plane Surface(s06) = {ll06};
s07=news; Plane Surface(s07) = {ll07};
s08=news; Plane Surface(s08) = {ll08};
s09=news; Plane Surface(s09) = {ll09};
s10=news; Plane Surface(s10) = {ll10};
s11=news; Plane Surface(s11) = {ll11};
s12=news; Plane Surface(s12) = {ll12};

bulk00 = {}; bulk45 = {}; bulk45n = {}; bulk90 = {};
cohev = {}; bulkel = {}; cohel = {};
bc_bot1 = {}; bc_top1 = {};
bc_bot2 = {}; bc_top2 = {};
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
  If (coh[i] == 1)
    nelay = 1;
  EndIf
  If (i==0)                     // First ply
    numv1[]  = Extrude {0,0,tp[i]} {Surface{s01}; Layers{nelay}; Recombine;};
    numv2[]  = Extrude {0,0,tp[i]} {Surface{s02}; Layers{nelay}; Recombine;};
    numv3[]  = Extrude {0,0,tp[i]} {Surface{s03}; Layers{nelay}; Recombine;};
    numv4[]  = Extrude {0,0,tp[i]} {Surface{s04}; Layers{nelay}; Recombine;};
    numv5[]  = Extrude {0,0,tp[i]} {Surface{s05}; Layers{nelay}; Recombine;};
    numv6[]  = Extrude {0,0,tp[i]} {Surface{s06}; Layers{nelay}; Recombine;};
    numv7[]  = Extrude {0,0,tp[i]} {Surface{s07}; Layers{nelay}; Recombine;};
    numv8[]  = Extrude {0,0,tp[i]} {Surface{s08}; Layers{nelay}; Recombine;};
    numv9[]  = Extrude {0,0,tp[i]} {Surface{s09}; Layers{nelay}; Recombine;};
    numv10[] = Extrude {0,0,tp[i]} {Surface{s10}; Layers{nelay}; Recombine;};
    numv11[] = Extrude {0,0,tp[i]} {Surface{s11}; Layers{nelay}; Recombine;};
    numv12[] = Extrude {0,0,tp[i]} {Surface{s12}; Layers{nelay}; Recombine;};
  Else                          // Remaining plies
    numv1[]  = Extrude {0,0,tp[i]} {Surface{numv1[0]}; Layers{nelay}; Recombine;};
    numv2[]  = Extrude {0,0,tp[i]} {Surface{numv2[0]}; Layers{nelay}; Recombine;};
    numv3[]  = Extrude {0,0,tp[i]} {Surface{numv3[0]}; Layers{nelay}; Recombine;};
    numv4[]  = Extrude {0,0,tp[i]} {Surface{numv4[0]}; Layers{nelay}; Recombine;};
    numv5[]  = Extrude {0,0,tp[i]} {Surface{numv5[0]}; Layers{nelay}; Recombine;};
    numv6[]  = Extrude {0,0,tp[i]} {Surface{numv6[0]}; Layers{nelay}; Recombine;};
    numv7[]  = Extrude {0,0,tp[i]} {Surface{numv7[0]}; Layers{nelay}; Recombine;};
    numv8[]  = Extrude {0,0,tp[i]} {Surface{numv8[0]}; Layers{nelay}; Recombine;};
    numv9[]  = Extrude {0,0,tp[i]} {Surface{numv9[0]}; Layers{nelay}; Recombine;};
    numv10[] = Extrude {0,0,tp[i]} {Surface{numv10[0]}; Layers{nelay}; Recombine;};
    numv11[] = Extrude {0,0,tp[i]} {Surface{numv11[0]}; Layers{nelay}; Recombine;};
    numv12[] = Extrude {0,0,tp[i]} {Surface{numv12[0]}; Layers{nelay}; Recombine;};
  EndIf
  // Save Volumes
  If (    sq[i] ==   0 && coh[i] == 0)  //   0 deg plies 
      bulk00  += {numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1]};
      bulkel  += {numv1[1],numv2[1],numv3[1],numv4[1]};
  ElseIf (sq[i] ==  45 && coh[i] == 0)  //  45 deg plies  
      bulk45  += {numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1]};
      bulkel  += {numv1[1],numv2[1],numv3[1],numv4[1]};
  ElseIf (sq[i] == -45 && coh[i] == 0)  // -45 deg plies  
      bulk45n += {numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1]};
      bulkel  += {numv1[1],numv2[1],numv3[1],numv4[1]};
  ElseIf (sq[i] ==  90 && coh[i] == 0)  //  90 deg plies  
      bulk90  += {numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1]};
      bulkel  += {numv1[1],numv2[1],numv3[1],numv4[1]};
  ElseIf (coh[i] ==  1)
      cohev   += {numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1]};
      cohel   += {numv1[1],numv2[1],numv3[1],numv4[1]};
  EndIf
  // Save BCs
  If(     coh[i] == 0 && i <= nlah-1 )
      bc_bot1  += {numv1[5],numv2[5]}; 
      bc_top1  += {numv3[3],numv4[3]};
  ElseIf( coh[i] == 0 && i  > nlah-1 )
      bc_bot2  += {numv1[5],numv2[5]}; 
      bc_top2  += {numv3[3],numv4[3]}; 
  EndIf
EndFor

// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Surface("BCBOU_FIXE1") = {bc_bot1[]};
Physical Surface("BCBOU_FIXE2") = {bc_bot2[]};
Physical Surface("BCBOU_DISP1") = {bc_top1[]};
Physical Surface("BCBOU_DISP2") = {bc_top2[]};
Physical Surface("BCBOU_PRESS") = {s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12};
Physical Surface("BCBOU_ZSYMM") = {numv1[0],numv2[0],numv3[0],numv4[0],numv5[0],numv6[0],numv7[0],numv8[0],numv9[0],numv10[0],numv11[0],numv12[0]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Material Codes
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Volume("MATER_PLY00")  = {bulk00[]};  // Bulk
Physical Volume("MATER_PLY-45") = {bulk45n[]};
Physical Volume("MATER_PLY45")  = {bulk45[]};
Physical Volume("MATER_PLY90")  = {bulk90[]};
Physical Volume("MATER_ELAST")  = {bulkel[]}; // elastic
Physical Volume("MATER_COHE")   = {cohev[]};  // Cohesive
Physical Volume("MATER_COEL")   = {cohel[]};  // Cohesive elastic

// - - - - - - - - - - - - - - - - - - - - - - -
// Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

Transfinite Surface{s01,s02,s03,s04};
Transfinite Surface{s09,s10,s11,s12};

Recombine Surface "*";

Mesh.Algorithm = 8;              // (8) Frontal-Delaunay for quads (11) Quasi-structured Quad
Mesh.RecombinationAlgorithm = 3; // Simple (2) Blossom full quad (3)
Mesh.Algorithm3D = 4;            // Frontal

// Mesh size constraints
Mesh.MeshSizeMin = le;
Mesh.MeshSizeMax = le;

// Additional settings
Mesh.MeshSizeFromPoints = 1;
Mesh.MeshSizeFromCurvature = 0;

OptimizeMesh "Relocate3D";
