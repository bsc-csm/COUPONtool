Mesh.MshFileVersion = 2.2;
/*

Purpose: Impact composite plate
Author: G. Guillamet
Date: January 2024
Last revision: July 2026

Inputs:
W	- Width plate
L	- Length plate
T	- Thickness plate
Lf      - Length window frame
Wf      - Width window frame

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
Lf = L - 2*frame;
Wf = W - 2*frame;

nnWc  = Ceil(Wc/le); // Number of Nodes center region
nnLc  = Ceil(Lc/le); // Number of Nodes center region
nnFr = Ceil(frame/lc_S); // Number of Nodes global

nnWo = Ceil((W-2.0*frame-Wc)/2.0/lc_S);
nnLo = Ceil((L-2.0*frame-Lc)/2.0/lc_S);

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

lc=lc_S;

// Plate
Rectangle(1) = {-L/2.,  -W/2.,  0.,  L,  W};
// Metallic support frame
Rectangle(2) = {-Lf/2., -Wf/2., 0., Lf, Wf};
// Refined region
Rectangle(3) = {-Lc/2., -Wc/2., 0., Lc, Wc};
// Clamp pads
Disk(4) = {-ghL/2., -ghW/2., 0., ghR};
Disk(5) = { ghL/2., -ghW/2., 0., ghR};
Disk(6) = { ghL/2.,  ghW/2., 0., ghR};
Disk(7) = {-ghL/2.,  ghW/2., 0., ghR};

// Create conformal partitions
allSurfaces[] = BooleanFragments{Surface{1, 2, 3};Delete;}{Surface{4, 5, 6, 7};Delete;};

bulk00 = {}; bulk45 = {};  bulk45n = {};
bulk90 = {}; cohev = {};
bc_leftbot = {}; bc_lefttop = {};
bc_rightbot = {}; bc_righttop = {};
// Extrude plies and save boundaries
/* numv[]      contains in the following order:
   numv[0]   = surfaceNumber of opposing Plane
   numv[1]   = volumeNumber of extruded Volume
   numv[...] = surfaceNumber of surrounding surfaces in the same
               order as in Line Loop
*/
currentSurfaces[] = allSurfaces[];
// Initial surfaces to extrude
currentSurfaces[] = allSurfaces[];

// Current z-coordinate
zCurrent = 0.0;

For i In {0:nlay-1}

  // Cohesive layers contain one element through the thickness
  nelay = nep;
  If (coh[i] == 1)
    nelay = 1;
  EndIf
  
  // Reset arrays for the current layer
  nextSurfaces[] = {};
  plyVolumes[]   = {};
  plyLaterals[]  = {};
  
  // Extrude every in-plane partition
  For j In {0:#currentSurfaces[]-1}
    ext[] = Extrude {0, 0, tp[i]} {Surface{currentSurfaces[j]};Layers{nelay};Recombine;};
    // ext[0]: opposing/top surface
    // ext[1]: generated volume
    // ext[2...]: lateral surfaces
    nextSurfaces[] += {ext[0]};
    plyVolumes[]   += {ext[1]};
    If (#ext[] > 2)
      For k In {2:#ext[]-1}
        plyLaterals[] += {ext[k]};
      EndFor
    EndIf
  EndFor

  // -------------------------------------------------
  // Save volumes according to ply orientation/type
  // -------------------------------------------------
  
  If (coh[i] == 1)
    cohev[] += {plyVolumes[]};
  ElseIf (sq[i] == 0)
    bulk00[] += {plyVolumes[]};
  ElseIf (sq[i] == 45)
    bulk45[] += {plyVolumes[]};
  ElseIf (sq[i] == -45)
    bulk45n[] += {plyVolumes[]};
  ElseIf (sq[i] == 90)
    bulk90[] += {plyVolumes[]};
  Else
    Printf("Warning: unsupported ply angle %g at layer %g", sq[i], i);
  EndIf

  // The upper surfaces become the starting surfaces
  // for the following ply
  currentSurfaces[] = nextSurfaces[];
  zCurrent += tp[i];

EndFor

// -------------------------------------------------
// Extrude clamps
// -------------------------------------------------

eps = 1e-6;
plateThickness = 0.0;
For i In {0:nlay-1}
  plateThickness += tp[i];
EndFor
Printf("Plate thickness = %g", plateThickness);
clamp1[] = Surface In BoundingBox{
    -ghL/2. - ghR - eps,
    -ghW/2. - ghR - eps,
     plateThickness - eps,
    -ghL/2. + ghR + eps,
    -ghW/2. + ghR + eps,
     plateThickness + eps
};
clamp2[] = Surface In BoundingBox{
     ghL/2. - ghR - eps,
    -ghW/2. - ghR - eps,
     plateThickness - eps,
     ghL/2. + ghR + eps,
    -ghW/2. + ghR + eps,
     plateThickness + eps
};
clamp3[] = Surface In BoundingBox{
     ghL/2. - ghR - eps,
     ghW/2. - ghR - eps,
     plateThickness - eps,
     ghL/2. + ghR + eps,
     ghW/2. + ghR + eps,
     plateThickness + eps
};
clamp4[] = Surface In BoundingBox{
    -ghL/2. - ghR - eps,
     ghW/2. - ghR - eps,
     plateThickness -eps,
    -ghL/2. + ghR + eps,
     ghW/2. + ghR + eps,
     plateThickness + eps
};

clamp1Top[] = {};
clamp1Vol[] = {};
clamp1Lat[] = {};
For j In {0:#clamp1[]-1}
  ext[] = Extrude {0, 0, 5.0} {
    Surface{clamp1[j]};
    Layers{1};
    Recombine;
  };
  // ext[0] = top surface
  // ext[1] = volume
  // ext[2...] = lateral surfaces
  clamp1Top[] += {ext[0]};
  clamp1Vol[] += {ext[1]};
  For k In {2:#ext[]-1}
    clamp1Lat[] += {ext[k]};
  EndFor
EndFor

clamp2Top[] = {};
clamp2Vol[] = {};
clamp2Lat[] = {};
For j In {0:#clamp2[]-1}
  ext[] = Extrude {0, 0, 5.0} {
    Surface{clamp2[j]};
    Layers{1};
    Recombine;
  };
  // ext[0] = top surface
  // ext[1] = volume
  // ext[2...] = lateral surfaces
  clamp2Top[] += {ext[0]};
  clamp2Vol[] += {ext[1]};
  For k In {2:#ext[]-1}
    clamp2Lat[] += {ext[k]};
  EndFor
EndFor

clamp3Top[] = {};
clamp3Vol[] = {};
clamp3Lat[] = {};
For j In {0:#clamp3[]-1}
  ext[] = Extrude {0, 0, 5.0} {
    Surface{clamp3[j]};
    Layers{1};
    Recombine;
  };
  // ext[0] = top surface
  // ext[1] = volume
  // ext[2...] = lateral surfaces
  clamp3Top[] += {ext[0]};
  clamp3Vol[] += {ext[1]};
  For k In {2:#ext[]-1}
    clamp3Lat[] += {ext[k]};
  EndFor
EndFor

clamp4Top[] = {};
clamp4Vol[] = {};
clamp4Lat[] = {};
For j In {0:#clamp4[]-1}
  ext[] = Extrude {0, 0, 5.0} {
    Surface{clamp4[j]};
    Layers{1};
    Recombine;
  };
  // ext[0] = top surface
  // ext[1] = volume
  // ext[2...] = lateral surfaces
  clamp4Top[] += {ext[0]};
  clamp4Vol[] += {ext[1]};
  For k In {2:#ext[]-1}
    clamp4Lat[] += {ext[k]};
  EndFor
EndFor

// Get impact region
impacSurf[] = Surface In BoundingBox{
-Lc/2.-eps, -Wc/2.-eps, plateThickness-eps,
 Lc/2.+eps,  Wc/2.+eps, plateThickness+eps
};

// Get frame region
allBotSurf[] = Surface In BoundingBox{
-L/2.-eps, -W/2.-eps, plateThickness-eps,
 L/2.+eps,  W/2.+eps, plateThickness+eps
};
windBotSurf[] = Surface In BoundingBox{
  -Lf/2.-eps, -Wf/2.-eps, plateThickness-eps,
   Lf/2.+eps,  Wf/2.+eps, plateThickness+eps
};
frameSurf[] = allBotSurf[];
frameSurf[] -= {windBotSurf[]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -

// Impact boundaries
Physical Surface("BC_WFRAME") = {frameSurf[]};
Physical Surface("BC_IMPREG") = {impacSurf[]};
Physical Surface("BC_CLAMP1") = {clamp1Top[]};
Physical Surface("BC_CLAMP2") = {clamp2Top[]};
Physical Surface("BC_CLAMP3") = {clamp3Top[]};
Physical Surface("BC_CLAMP4") = {clamp4Top[]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Material Codes
// - - - - - - - - - - - - - - - - - - - - - - -

Physical Volume("MATER_PLY00")  = {bulk00[]}; 
Physical Volume("MATER_PLY-45") = {bulk45n[]};
Physical Volume("MATER_PLY45")  = {bulk45[]};
Physical Volume("MATER_PLY90")  = {bulk90[]};
//Physical Volume("MATER_ELAST")  = {bulkel[]};
Physical Volume("MATER_CLAMPS")  = {clamp1Vol[],clamp2Vol[],clamp3Vol[],clamp4Vol[]};
If (cohesive==1)
  Physical Volume("MATER_COHE") = {cohev[]};  
  //Physical Volume("MATER_COEL") = {cohel[]};  
EndIf

// - - - - - - - - - - - - - - - - - - - - - - -
// Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

Mesh.CharacteristicLengthMin = le;
Mesh.CharacteristicLengthMax = lc_S;
Mesh.ElementOrder = 1;
MeshSize{PointsOf{Surface{impacSurf[]};}} = le;

Mesh.Algorithm = 8;                  // Frontal-Delaunay for quadrangles
Mesh.RecombinationAlgorithm = 3;     // Blossom full-quad recombination
Mesh.RecombineAll = 1;
Mesh.RecombineOptimizeTopology = 5;
Mesh.Smoothing = 10;
Recombine Surface "*";
Mesh 3;
Mesh.MshFileVersion = 2.2;
