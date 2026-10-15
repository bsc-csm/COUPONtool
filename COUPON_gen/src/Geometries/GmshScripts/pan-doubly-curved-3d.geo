/*
Purpose: Doubly curved circular parabolic composite reflector
Units: mm
Inputs: D, f, nlay, tp[], coh[], le
Conforming structured Hex8 mesh, square-to-disk mapping.
The laminate interfaces follow the normal of the bottom paraboloid.
*/
SetFactory("Built-in");
Include "inputs_geo.txt";
Include "inputs_msh.txt";

nep = 1;
If (D <= 0 || f <= 0 || le <= 0)
  Error("D, f and le must be positive");
EndIf
If (nlay < 1 || #tp[] != nlay || #coh[] != nlay)
  Error("Invalid nlay, tp[] or coh[]");
EndIf

nSide = 2*Max(2, Ceil(Pi*D/(8*le)));
nNode = nSide+1;
nPlane = nNode*nNode;
nCells = nSide*nSide;
nX = nNode*nSide;
nY = nSide*nNode;
R = D/2;
h = D*D/(16*f);
plateThickness = 0;
For k In {0:nlay-1}
  If (tp[k] <= 0 || (coh[k] != 0 && coh[k] != 1))
    Error(Sprintf("Invalid laminate entry k=%g", k));
  EndIf
  plateThickness += tp[k];
EndFor
Printf("D=%g mm, f=%g mm, h=%g mm, t=%g mm", D,f,h,plateThickness);
Printf("Grid: %g x %g in-plane cells",nSide,nSide);

P[] = {}; X[] = {}; Y[] = {}; Z[] = {};
XY[] = {}; XZ[] = {}; YZ[] = {};

// Points: P[k,j,i] = k*nPlane+j*nNode+i
offset = 0;
For k In {0:nlay}
  For j In {0:nSide}
    v = -1+2*j/nSide;
    For i In {0:nSide}
      u = -1+2*i/nSide;
      x = R*u*Sqrt(1-v*v/2);
      y = R*v*Sqrt(1-u*u/2);
      z = (x*x+y*y)/(4*f);
      nx = -x/(2*f);
      ny = -y/(2*f);
      norm = Sqrt(1+nx*nx+ny*ny);
      id = k*nPlane+j*nNode+i;
      P[id] = newp;
      Point(P[id]) = {x+offset*nx/norm, y+offset*ny/norm, z+offset/norm, le};
    EndFor
  EndFor
  If (k < nlay)
    offset += tp[k];
  EndIf
EndFor

// Unique X and Y curves on each interface
For k In {0:nlay}
  For j In {0:nSide}
    For i In {0:nSide-1}
      id = k*nX+j*nSide+i;
      a = k*nPlane+j*nNode+i;
      X[id] = newl;
      Line(X[id]) = {P[a],P[a+1]};
      Transfinite Curve {X[id]} = 2;
    EndFor
  EndFor
  For j In {0:nSide-1}
    For i In {0:nSide}
      id = k*nY+j*nNode+i;
      a = k*nPlane+j*nNode+i;
      Y[id] = newl;
      Line(Y[id]) = {P[a],P[a+nNode]};
      Transfinite Curve {Y[id]} = 2;
    EndFor
  EndFor
EndFor

// Through-thickness curves
For k In {0:nlay-1}
  For j In {0:nSide}
    For i In {0:nSide}
      id = k*nPlane+j*nNode+i;
      Z[id] = newl;
      Line(Z[id]) = {P[id],P[id+nPlane]};
      Transfinite Curve {Z[id]} = 2;
    EndFor
  EndFor
EndFor

// XY interface faces, normal +z
For k In {0:nlay}
  For j In {0:nSide-1}
    For i In {0:nSide-1}
      id = k*nCells+j*nSide+i;
      xa = k*nX+j*nSide+i;
      xb = xa+nSide;
      ya = k*nY+j*nNode+i;
      yb = ya+1;
      cl = newll;
      Curve Loop(cl) = {X[xa],Y[yb],-X[xb],-Y[ya]};
      XY[id] = news;
      Surface(XY[id]) = {cl};
      Transfinite Surface {XY[id]};
      Recombine Surface {XY[id]};
    EndFor
  EndFor
EndFor

// XZ side faces, normal -y
For k In {0:nlay-1}
  For j In {0:nSide}
    For i In {0:nSide-1}
      id = k*nX+j*nSide+i;
      xa = k*nX+j*nSide+i;
      xb = xa+nX;
      za = k*nPlane+j*nNode+i;
      zb = za+1;
      cl = newll;
      Curve Loop(cl) = {X[xa],Z[zb],-X[xb],-Z[za]};
      XZ[id] = news;
      Surface (XZ[id]) = {cl};
      Transfinite Surface {XZ[id]};
      Recombine Surface {XZ[id]};
    EndFor
  EndFor
EndFor

// YZ side faces, normal +x
For k In {0:nlay-1}
  For j In {0:nSide-1}
    For i In {0:nSide}
      id = k*nY+j*nNode+i;
      ya = k*nY+j*nNode+i;
      yb = ya+nY;
      za = k*nPlane+j*nNode+i;
      zb = za+nNode;
      cl = newll;
      Curve Loop(cl) = {Y[ya],Z[zb],-Y[yb],-Z[za]};
      YZ[id] = news;
      Surface (YZ[id]) = {cl};
      Transfinite Surface {YZ[id]};
      Recombine Surface {YZ[id]};
    EndFor
  EndFor
EndFor

// Closed hexahedral blocks
bcBottom[] = {}; bcTop[] = {}; bcRim[] = {};
bcXLeft[] = {}; bcXRight[] = {}; bcYFront[] = {}; bcYBack[] = {};
iply = 0; icoh = 0;
For k In {0:nlay-1}
  layerVolumes[] = {};
  If (coh[k] == 1)
    icoh += 1;
  Else
    iply += 1;
  EndIf
  For j In {0:nSide-1}
    For i In {0:nSide-1}
      b = k*nCells+j*nSide+i;
      t = b+nCells;
      xl = k*nY+j*nNode+i;
      xr = xl+1;
      yf = k*nX+j*nSide+i;
      yb = yf+nSide;
      // The Built-in kernel determines shell orientations automatically.
      // Use positive surface tags: negative tags may be interpreted as
      // nonexistent surface identifiers during Volume construction.
      sl = newsl;
      Surface Loop(sl) = {XY[b],XY[t],YZ[xl],YZ[xr],XZ[yf],XZ[yb]};
      vol = newv;
      Volume(vol) = {sl};
      Transfinite Volume {vol};
      layerVolumes[] += {vol};
      If (k == 0)
        bcBottom[] += {XY[b]};
      EndIf
      If (k == nlay-1)
        bcTop[] += {XY[t]};
      EndIf
      If (i == 0)
        bcRim[] += {YZ[xl]};
        bcXLeft[] += {YZ[xl]};
      EndIf
      If (i == nSide-1)
        bcRim[] += {YZ[xr]};
        bcXRight[] += {YZ[xr]};
      EndIf
      If (j == 0)
        bcRim[] += {XZ[yf]};
        bcYFront[] += {XZ[yf]};
      EndIf
      If (j == nSide-1)
        bcRim[] += {XZ[yb]};
        bcYBack[] += {XZ[yb]};
      EndIf
    EndFor
  EndFor
  If (coh[k] == 1)
    Physical Volume(Sprintf("INT%02g",icoh)) = {layerVolumes[]};
  Else
    Physical Volume(Sprintf("LAY%02g",iply)) = {layerVolumes[]};
  EndIf
EndFor
Physical Surface("BC_BOTTO") = {bcBottom[]};
Physical Surface("BC_TOP")   = {bcTop[]};
Physical Surface("BC_RIM")   = {bcRim[]};
Mesh.RecombineAll = 1;
Mesh.ElementOrder = 1;
Mesh.MshFileVersion = 2.2;
Mesh 3;