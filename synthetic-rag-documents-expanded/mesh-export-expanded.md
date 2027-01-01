# Synthetic Mesh Export, Colour and Wall-Thickness Guide

> Synthetic document for a RAG retrieval proof. Verification code: **MESH-PROOF-3814**.

![Mesh export flow](images/mesh-export-flow.png)

## 1. Purpose
Mesh export choices affect colour, units, topology, file size, downstream CAD comparison and inspection validity. A visually attractive preview mesh is not automatically a measurement mesh. Operators must preserve units, coordinate frame, colour attributes, normals, material groups and provenance metadata.

## 2. Format selection
Use **PLY** when vertex colour must be preserved. **STL does not preserve vertex colour**. OBJ can carry material references but may split attributes across files. glTF is useful for web visualisation. STEP is appropriate for CAD geometry, not dense scan meshes. Always state units explicitly; never rely on a downstream default.

| Format | Vertex colour | Units metadata | Typical use | Warning |
| --- | --- | --- | --- | --- |
| PLY | Yes | Header comments | Inspection archive | Check binary/ascii variant |
| STL | No | No reliable units | Printing / simple exchange | Colour and units lost |
| OBJ | Material based | Limited | Visualisation | External MTL dependency |
| glTF | Yes | Scene based | Web review | Transform hierarchy |
| STEP | CAD attributes | Yes | CAD model | Not dense mesh |
| PLY | Yes | Header comments | Inspection archive | Check binary/ascii variant |
| STL | No | No reliable units | Printing / simple exchange | Colour and units lost |
| OBJ | Material based | Limited | Visualisation | External MTL dependency |
| glTF | Yes | Scene based | Web review | Transform hierarchy |
| STEP | CAD attributes | Yes | CAD model | Not dense mesh |
| PLY | Yes | Header comments | Inspection archive | Check binary/ascii variant |
| STL | No | No reliable units | Printing / simple exchange | Colour and units lost |
| OBJ | Material based | Limited | Visualisation | External MTL dependency |
| glTF | Yes | Scene based | Web review | Transform hierarchy |
| STEP | CAD attributes | Yes | CAD model | Not dense mesh |
| PLY | Yes | Header comments | Inspection archive | Check binary/ascii variant |
| STL | No | No reliable units | Printing / simple exchange | Colour and units lost |
| OBJ | Material based | Limited | Visualisation | External MTL dependency |
| glTF | Yes | Scene based | Web review | Transform hierarchy |
| STEP | CAD attributes | Yes | CAD model | Not dense mesh |
| PLY | Yes | Header comments | Inspection archive | Check binary/ascii variant |
| STL | No | No reliable units | Printing / simple exchange | Colour and units lost |
| OBJ | Material based | Limited | Visualisation | External MTL dependency |
| glTF | Yes | Scene based | Web review | Transform hierarchy |
| STEP | CAD attributes | Yes | CAD model | Not dense mesh |
| PLY | Yes | Header comments | Inspection archive | Check binary/ascii variant |
| STL | No | No reliable units | Printing / simple exchange | Colour and units lost |
| OBJ | Material based | Limited | Visualisation | External MTL dependency |
| glTF | Yes | Scene based | Web review | Transform hierarchy |
| STEP | CAD attributes | Yes | CAD model | Not dense mesh |
| PLY | Yes | Header comments | Inspection archive | Check binary/ascii variant |
| STL | No | No reliable units | Printing / simple exchange | Colour and units lost |
| OBJ | Material based | Limited | Visualisation | External MTL dependency |
| glTF | Yes | Scene based | Web review | Transform hierarchy |
| STEP | CAD attributes | Yes | CAD model | Not dense mesh |
| PLY | Yes | Header comments | Inspection archive | Check binary/ascii variant |
| STL | No | No reliable units | Printing / simple exchange | Colour and units lost |
| OBJ | Material based | Limited | Visualisation | External MTL dependency |
| glTF | Yes | Scene based | Web review | Transform hierarchy |
| STEP | CAD attributes | Yes | CAD model | Not dense mesh |

## 3. Export records
| Record | Format | Colour preserved | Maximum edge | Purpose |
| --- | --- | --- | --- | --- |
| MESH-001 | STL | No | 0.3 mm | Preview |
| MESH-002 | OBJ | Yes | 0.4 mm | Archive |
| MESH-003 | glTF | No | 0.5 mm | Final |
| MESH-004 | PLY | Yes | 0.6 mm | Preview |
| MESH-005 | STL | No | 0.7 mm | Archive |
| MESH-006 | OBJ | Yes | 0.8 mm | Final |
| MESH-007 | glTF | No | 0.9 mm | Preview |
| MESH-008 | PLY | Yes | 1.0 mm | Archive |
| MESH-009 | STL | No | 0.2 mm | Final |
| MESH-010 | OBJ | Yes | 0.3 mm | Preview |
| MESH-011 | glTF | No | 0.4 mm | Archive |
| MESH-012 | PLY | Yes | 0.5 mm | Final |
| MESH-013 | STL | No | 0.6 mm | Preview |
| MESH-014 | OBJ | Yes | 0.7 mm | Archive |
| MESH-015 | glTF | No | 0.8 mm | Final |
| MESH-016 | PLY | Yes | 0.9 mm | Preview |
| MESH-017 | STL | No | 1.0 mm | Archive |
| MESH-018 | OBJ | Yes | 0.2 mm | Final |
| MESH-019 | glTF | No | 0.3 mm | Preview |
| MESH-020 | PLY | Yes | 0.4 mm | Archive |
| MESH-021 | STL | No | 0.5 mm | Final |
| MESH-022 | OBJ | Yes | 0.6 mm | Preview |
| MESH-023 | glTF | No | 0.7 mm | Archive |
| MESH-024 | PLY | Yes | 0.8 mm | Final |
| MESH-025 | STL | No | 0.9 mm | Preview |
| MESH-026 | OBJ | Yes | 1.0 mm | Archive |
| MESH-027 | glTF | No | 0.2 mm | Final |
| MESH-028 | PLY | Yes | 0.3 mm | Preview |
| MESH-029 | STL | No | 0.4 mm | Archive |
| MESH-030 | OBJ | Yes | 0.5 mm | Final |
| MESH-031 | glTF | No | 0.6 mm | Preview |
| MESH-032 | PLY | Yes | 0.7 mm | Archive |
| MESH-033 | STL | No | 0.8 mm | Final |
| MESH-034 | OBJ | Yes | 0.9 mm | Preview |
| MESH-035 | glTF | No | 1.0 mm | Archive |
| MESH-036 | PLY | Yes | 0.2 mm | Final |
| MESH-037 | STL | No | 0.3 mm | Preview |
| MESH-038 | OBJ | Yes | 0.4 mm | Archive |
| MESH-039 | glTF | No | 0.5 mm | Final |
| MESH-040 | PLY | Yes | 0.6 mm | Preview |
| MESH-041 | STL | No | 0.7 mm | Archive |
| MESH-042 | OBJ | Yes | 0.8 mm | Final |
| MESH-043 | glTF | No | 0.9 mm | Preview |
| MESH-044 | PLY | Yes | 1.0 mm | Archive |
| MESH-045 | STL | No | 0.2 mm | Final |
| MESH-046 | OBJ | Yes | 0.3 mm | Preview |
| MESH-047 | glTF | No | 0.4 mm | Archive |
| MESH-048 | PLY | Yes | 0.5 mm | Final |
| MESH-049 | STL | No | 0.6 mm | Preview |
| MESH-050 | OBJ | Yes | 0.7 mm | Archive |
| MESH-051 | glTF | No | 0.8 mm | Final |
| MESH-052 | PLY | Yes | 0.9 mm | Preview |
| MESH-053 | STL | No | 1.0 mm | Archive |
| MESH-054 | OBJ | Yes | 0.2 mm | Final |
| MESH-055 | glTF | No | 0.3 mm | Preview |
| MESH-056 | PLY | Yes | 0.4 mm | Archive |
| MESH-057 | STL | No | 0.5 mm | Final |
| MESH-058 | OBJ | Yes | 0.6 mm | Preview |
| MESH-059 | glTF | No | 0.7 mm | Archive |
| MESH-060 | PLY | Yes | 0.8 mm | Final |

## 4. Wall-thickness analysis
For synthetic wall-thickness analysis, maximum edge length must not exceed **0.5 millimetres**. Avoid **Fast preview** for final measurement because decimation can remove thin walls, small defects and sharp transitions. Sample both surfaces, reject grazing rays, report median and percentile thickness, and flag regions where opposite-surface association is ambiguous.

| Nominal wall | Minimum samples | Max edge | Report |
| --- | --- | --- | --- |
| 0.8 mm | 500 | 0.3 mm | Median + 5th percentile |
| 1.5 mm | 400 | 0.5 mm | Median + minimum region |
| 3.0 mm | 300 | 0.5 mm | Median + histogram |
| 6.0 mm | 200 | 0.8 mm | Median + map |
| 12.0 mm | 150 | 1.0 mm | Median + section |
| 0.8 mm | 500 | 0.3 mm | Median + 5th percentile |
| 1.5 mm | 400 | 0.5 mm | Median + minimum region |
| 3.0 mm | 300 | 0.5 mm | Median + histogram |
| 6.0 mm | 200 | 0.8 mm | Median + map |
| 12.0 mm | 150 | 1.0 mm | Median + section |
| 0.8 mm | 500 | 0.3 mm | Median + 5th percentile |
| 1.5 mm | 400 | 0.5 mm | Median + minimum region |
| 3.0 mm | 300 | 0.5 mm | Median + histogram |
| 6.0 mm | 200 | 0.8 mm | Median + map |
| 12.0 mm | 150 | 1.0 mm | Median + section |
| 0.8 mm | 500 | 0.3 mm | Median + 5th percentile |
| 1.5 mm | 400 | 0.5 mm | Median + minimum region |
| 3.0 mm | 300 | 0.5 mm | Median + histogram |
| 6.0 mm | 200 | 0.8 mm | Median + map |
| 12.0 mm | 150 | 1.0 mm | Median + section |
| 0.8 mm | 500 | 0.3 mm | Median + 5th percentile |
| 1.5 mm | 400 | 0.5 mm | Median + minimum region |
| 3.0 mm | 300 | 0.5 mm | Median + histogram |
| 6.0 mm | 200 | 0.8 mm | Median + map |
| 12.0 mm | 150 | 1.0 mm | Median + section |
| 0.8 mm | 500 | 0.3 mm | Median + 5th percentile |
| 1.5 mm | 400 | 0.5 mm | Median + minimum region |
| 3.0 mm | 300 | 0.5 mm | Median + histogram |
| 6.0 mm | 200 | 0.8 mm | Median + map |
| 12.0 mm | 150 | 1.0 mm | Median + section |
| 0.8 mm | 500 | 0.3 mm | Median + 5th percentile |
| 1.5 mm | 400 | 0.5 mm | Median + minimum region |
| 3.0 mm | 300 | 0.5 mm | Median + histogram |
| 6.0 mm | 200 | 0.8 mm | Median + map |
| 12.0 mm | 150 | 1.0 mm | Median + section |
| 0.8 mm | 500 | 0.3 mm | Median + 5th percentile |
| 1.5 mm | 400 | 0.5 mm | Median + minimum region |
| 3.0 mm | 300 | 0.5 mm | Median + histogram |
| 6.0 mm | 200 | 0.8 mm | Median + map |
| 12.0 mm | 150 | 1.0 mm | Median + section |

## 5. Quality checks
Check watertightness, manifold edges, self-intersections, normal orientation, duplicated vertices, isolated components, colour range, bounding box and units. Compare mesh volume and surface area against the previous approved version. Large unexplained changes require review before release.

## 6. Decimation rules
Decimation is allowed for visualisation, email review and web loading. It is not allowed to silently replace the measurement master. Keep original point cloud, full-resolution mesh, export settings and software version. Name preview files with `_preview` and final files with `_measurement`.

## 7. Retrieval test facts
- Colour mesh format: PLY, not STL.
- Wall-thickness maximum edge: 0.5 millimetres.
- Avoid Fast preview for final measurement.
- Verification code: MESH-PROOF-3814.
