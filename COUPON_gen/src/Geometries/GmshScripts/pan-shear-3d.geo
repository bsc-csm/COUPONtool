Mesh.MshFileVersion = 2.2;
/*

Purpose: Panel Shear
Author: G. Guillamet
Date: March 2026

Inputs:
W	- Width plate
L	- Length plate
T	- Thickness plate

Mesh:
lc_# 	- Characteristic Length of Edge/Point

*/

// - - - - - - - - - - - - - - - - - - - - - - -
// Inputs
// - - - - - - - - - - - - - - - - - - - - - - -

// Geometry and Mesh element size
Include "inputs_geo.txt";
Include "inputs_msh.txt";

// Frame inner dimension
nnWc  = Ceil(Wc/le); // Number of Nodes center region
nnLc  = Ceil(Lc/le); // Number of Nodes center region

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

lc=lc_S;

// Define points
p01 = newp; Point(p01) = {        0.0,    0.0, 0.0, lc}; // Exterior points
p02 = newp; Point(p02) = {   (L-Lf)/2,    0.0, 0.0, lc};
p03 = newp; Point(p03) = {   (L-Lc)/2,    0.0, 0.0, lc};
p04 = newp; Point(p04) = {   (L+Lc)/2,    0.0, 0.0, lc};

// Panel exterior lines
l01 = newl; Line(l01) = {p01,p02};
l02 = newl; Line(l02) = {p02,p03};
l03 = newl; Line(l03) = {p03,p04};
l04 = newl; Line(l04) = {p04,p05};

ll01=newll; Line Loop(ll01) = {l01,l49,-l37,l20};

// Plane surfaces
// Outer window frame
s01=news; Plane Surface(s01) = {ll01};

// Extrude plies and save boundaries
/* numv[]      contains in the following order:
   numv[0]   = surfaceNumber of opposing Plane
   numv[1]   = volumeNumber of extruded Volume
   numv[...] = surfaceNumber of surrounding surfaces in the same
               order as in Line Loop
*/

bulk00 = {}; bulk45 = {}; bulk45n = {};
bulk90 = {}; bulkel = {}; cohel = {};

cohev = {};
bc_side = {}; bc_bot = {}; bc_top = {};
For i In {0:(nlay-1)}
  // Set number of elements in thickness direction (only 1 for cohesive elements)
  nelay = nep;
  If (cohesive == 1 && coh[i] == 1)
   nelay = 1;
  EndIf

  If (i==0)                     // First ply

   If (cohesive == 1)
    numv1[] = Extrude {0,0,tp[i]} {Surface{s01}; Layers{nelay}; Recombine;};
   Else
    numv1[]  = Extrude {0,0,tp[i]} {Surface{s01}; Layers{nelay}; Recombine;};
   EndIf

  Else                          // Remaining plies

   If (cohesive == 1)
    numv1[] = Extrude {0,0,tp[i]} {Surface{numv1[0]}; Layers{nelay}; Recombine;};
   Else
    numv1[]  = Extrude {0,0,tp[i]} {Surface{numv1[0]}; Layers{nelay}; Recombine;};
   EndIf
  EndIf

  // Save Volumes
  If (cohesive == 1)
   If (    sq[i] == 0   && coh[i] == 0)   // 0 deg plies
     bulk00  += {numv25[1]};
     bulkel  += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1]};
     //bulk00  += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1],numv25[1]};
   ElseIf (sq[i] == 45  && coh[i] == 0)   // 45 deg plies
     bulk45  += {numv25[1]};
     bulkel  += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1]};
     //bulk45  += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1],numv25[1]};
   ElseIf (sq[i] == 90  && coh[i] == 0)   // 90deg plies 
     bulk90  += {numv25[1]};
     bulkel  += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1]};
     //bulk90  += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1],numv25[1]};
   ElseIf (sq[i] == -45 && coh[i] == 0)  // -45deg plies
     bulk45n += {numv25[1]};
     bulkel  += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1]};
     //bulk45n  += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1],numv25[1]};
   ElseIf (coh[i] == 1)                  // cohesives
     cohev   += {numv25[1]};
     cohel   += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1]};
     //cohev   += {numv1[1],numv2[1],numv3[1],numv4[1],numv5[1],numv6[1],numv7[1],numv8[1],numv9[1],numv10[1],numv11[1],numv12[1],numv13[1],numv14[1],numv15[1],numv16[1],numv17[1],numv18[1],numv19[1],numv20[1],numv21[1],numv22[1],numv23[1],numv24[1],numv25[1]};
   EndIf
  Else
   
  EndIf

  // Save BCs
  bc_side += {numv1[2],numv2[2],numv3[2],numv4[2],numv5[2],numv9[4],numv10[4],numv11[4],numv12[4],numv13[4]};
  bc_bot  += {numv13[5],numv14[5],numv15[5],numv16[5],numv1[5]};
  bc_top  += {numv5[3],numv6[3],numv7[3],numv8[3],numv9[3],numv9[3]};

EndFor

// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -

// Impact boundaries
Physical Surface("BCBOU_WICENBOT")     = {s18,s22,s25,s17,s19,s20,s24,s21,s23};
Physical Surface("BCBOU_WILATBORIGHT") = {s06,s07,s08};
Physical Surface("BCBOU_WILATBOLEFT")  = {s14,s15,s16};
Physical Surface("BCBOU_WILATTOP")     = {s10,s11,s12};
Physical Surface("BCBOU_WILATBOT")     = {s02,s03,s04};
Physical Surface("BCBOU_WICENTOP")     = {numv25[0]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Material Codes
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Volume("MATER_PLY00")  = {bulk00[]}; // Bulk
Physical Volume("MATER_PLY-45") = {bulk45n[]};
Physical Volume("MATER_PLY45")  = {bulk45[]};
Physical Volume("MATER_PLY90")  = {bulk90[]};
Physical Volume("MATER_ELAST")  = {bulkel[]}; // elastic
If (cohesive==1)
  Physical Volume("MATER_COHE") = {cohev[]};  // Cohesive
  Physical Volume("MATER_COEL") = {cohel[]};  // Cohesive elastic
EndIf

// - - - - - - - - - - - - - - - - - - - - - - -
// Sets
// - - - - - - - - - - - - - - - - - - - - - - -

// - - - - - - - - - - - - - - - - - - - - - - -
// Structured Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

If(struct==1)
  Transfinite Surface {s01:s25};
  // Center square
  Transfinite Line {l08,l18,l25,l31,l34,l36} = nnWc+1;
  Transfinite Line {l03,l22,l28,l13,l33,l35} = nnLc+1;
  // Out cut-off frame
  Transfinite Line {l06,l20,l49,l51,l55,l59} = nnFr+1;
  Transfinite Line {l10,l16,l50,l54,l58,l60} = nnFr+1;
  Transfinite Line {l01,l15,l43,l47,l37,l39} = nnFr+1;
  Transfinite Line {l05,l11,l38,l42,l46,l48} = nnFr+1;
  // Between frame and refined region
  Transfinite Line {l07,l19,l24,l32,l52,l56} = nnWo+1;
  Transfinite Line {l09,l17,l26,l30,l53,l57} = nnWo+1;
  Transfinite Line {l02,l14,l21,l29,l40,l44} = nnLo+1;
  Transfinite Line {l04,l12,l23,l27,l41,l45} = nnLo+1;
  Recombine Surface "*";
EndIf
