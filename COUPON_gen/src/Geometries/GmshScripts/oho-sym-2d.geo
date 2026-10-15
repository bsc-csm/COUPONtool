Mesh.MshFileVersion = 2.2;
/*

Purpose: Open-hole geometry - one quarter
Author: G. Guillamet
Date: January 2026

Inputs:
L	- Width 
H	- Length 
a       - Radius hole

Mesh:
lc_# 	- Characteristic Length of Edge/Point

*/

// - - - - - - - - - - - - - - - - - - - - - - -
// Inputs
// - - - - - - - - - - - - - - - - - - - - - - -

// Geometry and Mesh element size
Include "inputs_geo.txt";
Include "inputs_msh.txt";
//H =150;
//L =100;
//a =10;

//le =20; 
//lc_S=20; 
//order=1;
//eltyp=0;

// - - - - - - - - - - - - - - - - - - - - - - -
// Pre-calculations and fixed parameters
// - - - - - - - - - - - - - - - - - - - - - - -           

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

// Define points
p01 = newp; Point(p01) = {          0.,       0., 0.0}; 
p02 = newp; Point(p02) = {           a,       0., 0.0};
p03 = newp; Point(p03) = {           L,       0., 0.0};
p04 = newp; Point(p04) = {           L,        H, 0.0};
p05 = newp; Point(p05) = {          0.,        H, 0.0};
p06 = newp; Point(p06) = {          0.,        a, 0.0};

// Coupon exterior lines
l01 = newl; Line(l01) = {p02,p03};
l02 = newl; Line(l02) = {p03,p04};
l03 = newl; Line(l03) = {p04,p05};
l04 = newl; Line(l04) = {p05,p06};
l05 = newl; Circle(l05) = {p02,p01,p06};

// Outer window frame
ll01=newcl; Curve Loop(ll01) = {l01,l02,l03,l04,-l05};

// Plane surfaces
s01=news; Plane Surface(s01) = {ll01};

// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Line("BCBOU_TOP") = l03;
Physical Line("BCBOU_HOLE") = l05;
Physical Line("BCBOU_LEFT") = l04;
Physical Line("BCBOU_RIGHT") = l02;
Physical Line("BCBOU_BOTTOM") = l01;

// - - - - - - - - - - - - - - - - - - - - - - -
// Material Codes
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Surface("MATER")  = s01;  

// - - - - - - - - - - - - - - - - - - - - - - -
// Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

// Element type
Mesh.RecombineAll = eltyp; 

// 2nd order
Mesh.ElementOrder = order;

Mesh.MeshSizeFromPoints = 0;
Mesh.MeshSizeFromCurvature = 0;
Mesh.MeshSizeExtendFromBoundary = 0;

// Bias definition
lcMin = le;   
lcMax = lc_S;  
Lbias = Sqrt(L^2 +H2);   

// Distance from bottom-left corner (Point 1)
Field[1] = Distance;
Field[1].NodesList = {p01};
Field[1].Sampling = 200;

// Exponential growth (smooth geometric-like progression)
Field[2] = MathEval;
Field[2].F = Sprintf("%g*Exp(Log(%g/%g)*F1/%g)", lcMin, lcMax, lcMin, Lbias);

// Apply field
Background Field = 2;

Mesh 2;
