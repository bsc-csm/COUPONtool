/*

DCB/ENF/MMB - 2d

Inputs:
L	- Length
T	- Thickness
nply	- Number of Plies
tc      - Thickness cohesive element
a0      - Initial crack length

Mesh:
le_x_a    - El. size x-direction arm pre-crack
le_x_c    - El. size x-direction crack tip
le_x_b    - El. size x-direction back
le_y_a    - El. size y-direction arm thickness

Options:
coh_precrack  - Include cohesive elements at precrack

*/

// - - - - - - - - - - - - - - - - - - - - - - -
// Inputs
// - - - - - - - - - - - - - - - - - - - - - - -

// Geometry
L    = 102.000;
T    =   3.120;
tc   =   1.0e-4;
a0   =  31.200;

// Mesh
le_x_a  =  0.40;
le_x_c  =  0.20;
le_x_b  =  0.20;
le_y_a  =  0.75;

// Cohesive elements at precrack
coh_precrack = 1;

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

// Num. nodes according to the user-defined element size
nnXa = Ceil(a0/le_x_a);       // num. nodes arm pre-crack x-direction
nnXc = Ceil((L/2-a0)/le_x_c); // num. nodes arm crack tip x-direction
nnXL = Ceil(L/2/le_x_b);      // num. nodes arm back x-direction
nnYa = Ceil(T/2/le_y_a);      // num. nodes arm thickness

// Define points
p01 = newp; Point(p01) = { 0,         0, 0}; // Bot arm
p02 = newp; Point(p02) = { L/2,       0, 0};
p03 = newp; Point(p03) = { L-a0,      0, 0};
p04 = newp; Point(p04) = { L,         0, 0};
p05 = newp; Point(p05) = { L,       T/2, 0};
p06 = newp; Point(p06) = { L-a0,    T/2, 0};
p07 = newp; Point(p07) = { L/2,     T/2, 0};
p08 = newp; Point(p08) = { 0,       T/2, 0};
p09 = newp; Point(p09) = { 0,    T/2+tc, 0}; // Top arm
p10 = newp; Point(p10) = { L/2,  T/2+tc, 0};
p11 = newp; Point(p11) = { L-a0, T/2+tc, 0};
p12 = newp; Point(p12) = { L,    T/2+tc, 0};
p13 = newp; Point(p13) = { L,      T+tc, 0};
p14 = newp; Point(p14) = { L-a0,   T+tc, 0};
p15 = newp; Point(p15) = { L/2,    T+tc, 0};
p16 = newp; Point(p16) = { 0,      T+tc, 0};

// Define lines
l01 = newl; Line(l01) = {p01,p02}; // Bot arm
l02 = newl; Line(l02) = {p02,p03};
l03 = newl; Line(l03) = {p03,p04};
l04 = newl; Line(l04) = {p04,p05};
l05 = newl; Line(l05) = {p06,p05};
l06 = newl; Line(l06) = {p07,p06};
l07 = newl; Line(l07) = {p08,p07};
l08 = newl; Line(l08) = {p08,p01};
l09 = newl; Line(l09) = {p03,p06};
l10 = newl; Line(l10) = {p02,p07};
l11 = newl; Line(l11) = {p09,p10}; // Top arm
l12 = newl; Line(l12) = {p10,p11};
l13 = newl; Line(l13) = {p11,p12};
l14 = newl; Line(l14) = {p12,p13};
l15 = newl; Line(l15) = {p13,p14};
l16 = newl; Line(l16) = {p14,p15};
l17 = newl; Line(l17) = {p15,p16};
l18 = newl; Line(l18) = {p16,p09};
l19 = newl; Line(l19) = {p11,p14};
l20 = newl; Line(l20) = {p10,p15};
l21 = newl; Line(l21) = {p08,p09}; // Interface
l22 = newl; Line(l22) = {p06,p11};
l23 = newl; Line(l23) = {p07,p10};
If (coh_precrack)
  l24 = newl; Line(l24) = {p05,p12};
EndIf

// Line loop
ll01=newll; Line Loop(ll01) = {l01,l10,-l07,l08};    // Bot arm
ll02=newll; Line Loop(ll02) = {l02,l09,-l06,-l10};
ll03=newll; Line Loop(ll03) = {l03,l04,-l05,-l09};
ll04=newll; Line Loop(ll04) = {l11,l20,l17,l18};    // Top arm
ll05=newll; Line Loop(ll05) = {l12,l19,l16,-l20};
ll06=newll; Line Loop(ll06) = {l13,l14,l15,-l19};
ll07=newll; Line Loop(ll07) = {l07,l23,-l11,-l21}; // Interface
ll08=newll; Line Loop(ll08) = {l06,l22,-l12,-l23};
If (coh_precrack)                  // Cohesive elements at pre-crack
  ll09=newll; Line Loop(ll09) = {l05,l24,-l13,-l22};
EndIf

// Surfaces
s01=news; Plane Surface(s01) = {ll01}; // Bot arm
s02=news; Plane Surface(s02) = {ll02};
s03=news; Plane Surface(s03) = {ll03};
s04=news; Plane Surface(s04) = {ll04}; // Top arm
s05=news; Plane Surface(s05) = {ll05};
s06=news; Plane Surface(s06) = {ll06};
s07=news; Plane Surface(s07) = {ll07}; // Interface
s08=news; Plane Surface(s08) = {ll08};
If (coh_precrack)                  // Cohesive elements at pre-crack
  s09=news; Plane Surface(s09) = {ll09};
EndIf

// - - - - - - - - - - - - - - - - - - - - - - -
// Material Codes
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Surface("MATER_BULK") = {s01,s02,s03,s04,s05,s06};
Physical Surface("MATER_COHE") = {s07,s08};
If (coh_precrack)                  // Cohesive elements at pre-crack
  Physical Surface("MATER_PCRA") = {s09};
EndIf

// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -

//Physical Point("BCNOD_PTOP")   = {p13};
//Physical Point("BCNOD_PMID")   = {p15};

Physical Line("BCBOU_TOP-RIGHT")  = {l15};
Physical Line("BCBOU_TOP-MIDDLE") = {l16};
Physical Line("BCBOU_TOP-LEFT")   = {l17};
Physical Line("BCBOU_BOT-RIGHT")  = {l03};
Physical Line("BCBOU_BOT-MIDDLE") = {l02};
Physical Line("BCBOU_BOT-LEFT")   = {l01};
Physical Line("BCBOU_TOP-FRONT")  = {l14};
Physical Line("BCBOU_BOT-FRONT")  = {l04};
Physical Line("BCBOU_BACK")       = {l18,l21,l08};

// - - - - - - - - - - - - - - - - - - - - - - -
// Structured Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

// Structured mesh
Transfinite Line {l03, l05, l13, l15} = nnXa;
Transfinite Line {l02, l06, l12, l16} = nnXc;
Transfinite Line {l01, l07, l11, l17} = nnXL;
Transfinite Line {l04, l09, l10, l08} = nnYa;
Transfinite Line {l14, l18, l19, l20} = nnYa;
Transfinite Line {l21:l23} = 1;
If (coh_precrack)
  Transfinite Line {l24} = 1;   // Force one element thickness cohesive
EndIf
Transfinite Surface {s01:s09};

Recombine Surface "*";

