/*
Purpose: Cylindrically curved composite panel
Author: Adapted from G. Guillamet flat-panel script
Date: October 2026

Inputs:
L  - Chord length of bottom surface
W  - Width
R  - Radius of curvature of bottom surface

The panel is curved in XZ and extruded along Y.
*/

// -------------------------------------------------
// Inputs
// -------------------------------------------------

Include "inputs_geo.txt";
Include "inputs_msh.txt";

// R must be defined in inputs_geo.txt

lc  = le;
nep = 1;

eps = 1e-6;

// Number of elements along the arc and width
alpha = Asin(L/(2*R));
arcLength = 2*R*alpha;

nArc = Max(1, Ceil(arcLength/le));
nW   = Max(1, Ceil(W/le));

If (R <= L/2)
  Error("R must be greater than L/2");
EndIf

// -------------------------------------------------
// Calculate laminate thickness
// -------------------------------------------------

plateThickness = 0;

For i In {0:nlay-1}
  plateThickness += tp[i];
EndFor

Printf("Panel thickness = %g", plateThickness);
Printf("Opening angle (deg) = %g", 2*alpha*180/Pi);
Printf("Bottom arc length = %g", arcLength);

// -------------------------------------------------
// Generate radial interfaces
// -------------------------------------------------

// Center of curvature in the XZ plane
zc = -R*Cos(alpha);

pc = newp;
Point(pc) = {0, -W/2, zc, lc};

// Arrays of points and circular arcs
pLeft[]  = {};
pRight[] = {};
arcs[]   = {};
radial[] = {};

r = R;

For i In {0:nlay}

  x = r*Sin(alpha);
  z = zc + r*Cos(alpha);

  pl = newp;
  Point(pl) = {-x, -W/2, z, lc};

  pr = newp;
  Point(pr) = { x, -W/2, z, lc};

  pLeft[]  += {pl};
  pRight[] += {pr};

  a = newl;
  Circle(a) = {pl, pc, pr};
  arcs[] += {a};

  Transfinite Curve {a} = nArc+1;

  If (i < nlay)
    r += tp[i];
  EndIf

EndFor

// Radial lines connecting successive interfaces
For i In {0:nlay-1}

  lr = newl;
  Line(lr) = {pRight[i], pRight[i+1]};

  ll = newl;
  Line(ll) = {pLeft[i+1], pLeft[i]};

  radial[] += {lr, ll};

  nelay = nep;
  If (coh[i] == 1)
    nelay = 1;
  EndIf

  Transfinite Curve {lr, ll} = nelay+1;

EndFor

// -------------------------------------------------
// Generate ply and cohesive volumes
// -------------------------------------------------

ply_all[] = {};
int_all[] = {};

bcLeft[]   = {};
bcRight[]  = {};
bcBottom[] = {};

iply = 0;
icoh = 0;

For i In {0:nlay-1}

  nelay = nep;

  If (coh[i] == 1)
    icoh += 1;
    nelay = 1;
  ElseIf (coh[i] == 0)
    iply += 1;
  Else
    Error(Sprintf("Unsupported coh[%g] = %g",
                  i, coh[i]));
  EndIf

  // Each cross-section has four edges:
  // inner arc, right radial, outer arc, left radial

  lr = radial[2*i];
  ll = radial[2*i+1];

  cl = newcl;
  Curve Loop(cl) = {
    arcs[i], lr, -arcs[i+1], ll
  };

  s = news;
  Surface(s) = {cl};

  Transfinite Surface {s};
  Recombine Surface {s};

  // Extrusion across the width
  ext[] = Extrude {0, W, 0} {
    Surface{s};
    Layers{nW};
    Recombine;
  };

  vol = ext[1];

  If (coh[i] == 1)
    Physical Volume(Sprintf("INT%02g", icoh)) = {vol};
    int_all[] += {vol};
  Else
    Physical Volume(Sprintf("LAY%02g", iply)) = {vol};
    ply_all[] += {vol};
  EndIf

  // Lateral surfaces follow the curve-loop order
  bcBottomCandidate = ext[2];
  bcRight[] += {ext[3]};
  bcLeft[]  += {ext[5]};

  If (i == 0)
    bcBottom[] += {bcBottomCandidate};
  EndIf

EndFor

// -------------------------------------------------
// Boundary conditions
// -------------------------------------------------

Physical Surface("BC_XLEFT") = {bcLeft[]};
Physical Surface("BC_XRIGH") = {bcRight[]};
Physical Surface("BC_BOTTO") = {bcBottom[]};

// -------------------------------------------------
// Mesh
// -------------------------------------------------

Mesh.RecombineAll = 1;
Mesh.MshFileVersion = 2.2;
Mesh 3;
