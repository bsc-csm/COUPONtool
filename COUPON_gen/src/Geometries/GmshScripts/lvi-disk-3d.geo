/*

Purpose: Impact circular plate
Author: G. Guillamet
Standard: -
Date: August 2026
Last revision: August 2026

Inputs:
R	- Plate radius
T	- Plate thickness 

Mesh:
lc_# 	- Characteristic Length of Edge/Point

*/
SetFactory("OpenCASCADE");

// - - - - - - - - - - - - - - - - - - - - - - -
// Inputs
// - - - - - - - - - - - - - - - - - - - - - - -

// Geometry and Mesh element size

Include "inputs_geo.txt";
Include "inputs_msh.txt";

// Number of elements in clamp pad thickness
necp = Ceil(ghT/lc_S);

eps = 1e-6;

// - - - - - - - - - - - - - - - - - - - - - - -
// Start of Code
// - - - - - - - - - - - - - - - - - - - - - - -

lc=lc_S;

// Plate
Disk(1) = {0., 0., 0., R};

// -------------------------------------------------
// Extrude layup and save layers
// -------------------------------------------------

// Extrude plies and save boundaries
/* numv[]      contains in the following order:
   numv[0]   = surfaceNumber of opposing Plane
   numv[1]   = volumeNumber of extruded Volume
   numv[...] = surfaceNumber of surrounding surfaces in the same
               order as in Line Loop
*/

ply_all_elas[] = {};
int_all_elas[] = {};

currentSurf[] = {cenSurf[], outSurf[]};
botSurf[] = {outSurf[]};

zBot = 0.;
iply = 0;
icoh = 0;
For i In {0:nlay-1}

  Printf("i = %g", i);
  nelay = nep;
  If (coh[i] == 1)
    icoh = icoh + 1;
    nelay = 1;
  Else
    iply = iply + 1;
  EndIf

  zTop = zBot + tp[i];

  // One operation for all adjacent surfaces
  extAll[] = Extrude {0, 0, tp[i]} {
    Surface{currentSurf[]};
    Layers{nelay};
    Recombine;
  };

  // Recover all volumes belonging to this ply
  plyVolumesAll[] = Volume In BoundingBox{
    -L/2.-eps, -W/2.-eps, zBot-eps,
     L/2.+eps,  W/2.+eps, zTop+eps
  };

  // Central volumes (refined region)
  plyVolumesCen[] = Volume In BoundingBox{
    -Lc/2.-eps, -Wc/2.-eps, zBot-eps,
     Lc/2.+eps,  Wc/2.+eps, zTop+eps
  };
  If (coh[i] == 1)
    Physical Volume(Sprintf("INT%02gD", icoh),i+1) = {plyVolumesCen[]};
    int_all_dama += {plyVolumesCen[]};
  ElseIf (coh[i] == 0)
    Physical Volume(Sprintf("LAY%02gD", iply),i+1) = {plyVolumesCen[]};
    ply_all_dama += {plyVolumesCen[]};
  Else
    Error(Sprintf("Unsupported layer sq[%g] = %g",i, sq[i]));
  EndIf

  // Everything else is the elastic region
  plyVolumesOut[] = plyVolumesAll[];
  plyVolumesOut[] -= {plyVolumesCen[]};
  If (coh[i] == 1)
    Physical Volume(Sprintf("INT%02gE", icoh),i+nlay+1) = {plyVolumesOut[]};
    int_all_elas += {plyVolumesOut[]};
  ElseIf (coh[i] == 0)
    Physical Volume(Sprintf("LAY%02gE", iply),i+nlay+1) = {plyVolumesOut[]};
    ply_all_elas += {plyVolumesOut[]};
  Else
    Error(Sprintf("Unsupported layer sq[%g] = %g",i, sq[i]));
  EndIf

  // Recover the new source surfaces for the next ply
  nextSurf[] = Surface In BoundingBox{
    -L/2.-eps, -W/2.-eps, zTop-eps,
     L/2.+eps,  W/2.+eps, zTop+eps
  };

  currentSurf[] = nextSurf[];
  zBot = zTop;

EndFor

plateThickness = 0.0;
For i In {0:nlay-1}
  plateThickness += tp[i];
EndFor
Printf("Plate thickness = %g", plateThickness);

// - - - - - - - - - - - - - - - - - - - - - - -
// Boundary Conditions
// - - - - - - - - - - - - - - - - - - - - - - -


// Impact boundaries
Physical Surface("BC_IMPREG") = {impactSurf[]};
Physical Surface("BC_SSIDES") = {botSurf[]};

// - - - - - - - - - - - - - - - - - - - - - - -
// Mesh
// - - - - - - - - - - - - - - - - - - - - - - -

Mesh.ElementOrder = 1;

Mesh.CharacteristicLengthMin = le;    
Mesh.CharacteristicLengthMax = lc_S;  

// Quadrilateral surface mesh
Mesh.Algorithm = 8;                  // Frontal-Delaunay for quadrangles
Mesh.RecombinationAlgorithm = 3;     // Blossom full-quad recombination
Mesh.RecombineAll = 1;
Mesh.RecombineOptimizeTopology = 5;
Mesh.Smoothing = 5;

Mesh.MshFileVersion = 2.2;
Mesh 3;
