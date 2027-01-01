# Synthetic AuroraScan X2 Scanner Calibration and Troubleshooting Guide

> Synthetic document for a RAG retrieval proof. AuroraScan X2, all codes, thresholds, people, sites and procedures are fictional. Verification code: **SCAN-PROOF-7429**.

![Scanner calibration flow](images/scanner-calibration-flow.png)

## 1. Purpose and scope
The AuroraScan X2 captures dense point clouds of manufactured parts and industrial equipment. Calibration controls angular and scale errors before registration, CAD comparison, surface reconstruction and wall-thickness estimation. Small calibration errors become seams between overlapping scans, biased dimensions and false defect indications. Operators calibrate at session start, after transport, after temperature change, after impact, and whenever registration residuals rise.

## 2. Safety and preparation
Inspect the optical window, target, cables, tripod and mounting fixture. Clean the lens only with a dry micro-fibre cloth. Do not use compressed air directly on the optical window. Confirm the target is clean, flat, undamaged, firmly mounted and visible to both cameras. Remove reflective objects that create saturated regions. Record ambient temperature, target identifier, firmware version and operator initials.

## 3. Calibration validity rules
A calibration is valid for **eight hours** under stable conditions. Repeat sooner if temperature changes by more than **three degrees Celsius**, the scanner is transported or dropped, the target moves, or residual error exceeds the accepted threshold. Dense points do not correct poor calibration; they only produce a denser incorrect model.

| Record | Validity | Temperature change limit | Mean residual | Decision |
| --- | --- | --- | --- | --- |
| CAL-001 | 9 h | 3 C | 0.023 mm | Pass |
| CAL-002 | 10 h | 4 C | 0.026 mm | Pass |
| CAL-003 | 11 h | 5 C | 0.029 mm | Pass |
| CAL-004 | 12 h | 2 C | 0.032 mm | Pass |
| CAL-005 | 8 h | 3 C | 0.035 mm | Pass |
| CAL-006 | 9 h | 4 C | 0.038 mm | Pass |
| CAL-007 | 10 h | 5 C | 0.041 mm | Review |
| CAL-008 | 11 h | 2 C | 0.044 mm | Pass |
| CAL-009 | 12 h | 3 C | 0.047 mm | Pass |
| CAL-010 | 8 h | 4 C | 0.050 mm | Pass |
| CAL-011 | 9 h | 5 C | 0.053 mm | Pass |
| CAL-012 | 10 h | 2 C | 0.056 mm | Pass |
| CAL-013 | 11 h | 3 C | 0.059 mm | Pass |
| CAL-014 | 12 h | 4 C | 0.062 mm | Review |
| CAL-015 | 8 h | 5 C | 0.065 mm | Pass |
| CAL-016 | 9 h | 2 C | 0.068 mm | Pass |
| CAL-017 | 10 h | 3 C | 0.071 mm | Pass |
| CAL-018 | 11 h | 4 C | 0.074 mm | Pass |
| CAL-019 | 12 h | 5 C | 0.077 mm | Pass |
| CAL-020 | 8 h | 2 C | 0.080 mm | Pass |
| CAL-021 | 9 h | 3 C | 0.083 mm | Review |
| CAL-022 | 10 h | 4 C | 0.086 mm | Pass |
| CAL-023 | 11 h | 5 C | 0.089 mm | Pass |
| CAL-024 | 12 h | 2 C | 0.092 mm | Pass |
| CAL-025 | 8 h | 3 C | 0.095 mm | Pass |
| CAL-026 | 9 h | 4 C | 0.098 mm | Pass |
| CAL-027 | 10 h | 5 C | 0.101 mm | Pass |
| CAL-028 | 11 h | 2 C | 0.104 mm | Review |
| CAL-029 | 12 h | 3 C | 0.107 mm | Pass |
| CAL-030 | 8 h | 4 C | 0.110 mm | Pass |
| CAL-031 | 9 h | 5 C | 0.113 mm | Pass |
| CAL-032 | 10 h | 2 C | 0.116 mm | Pass |
| CAL-033 | 11 h | 3 C | 0.119 mm | Pass |
| CAL-034 | 12 h | 4 C | 0.122 mm | Pass |
| CAL-035 | 8 h | 5 C | 0.125 mm | Review |
| CAL-036 | 9 h | 2 C | 0.128 mm | Pass |
| CAL-037 | 10 h | 3 C | 0.131 mm | Pass |
| CAL-038 | 11 h | 4 C | 0.134 mm | Pass |
| CAL-039 | 12 h | 5 C | 0.137 mm | Pass |
| CAL-040 | 8 h | 2 C | 0.140 mm | Pass |

## 4. Step-by-step procedure
1. Warm up the scanner for fifteen synthetic minutes.
2. Position the target at the marked distance and angle.
3. Capture the full calibration pattern without hand occlusion.
4. Review residual, coverage and saturated-pixel warnings.
5. Capture two overlapping scans of a known artefact.
6. Inspect sharp edges for double surfaces.
7. Save calibration record, residual plot and diagnostic log.
8. Release the scanner only when every acceptance rule passes.

## 5. Acceptance criteria
| Check | Accept | Review | Reject |
| --- | --- | --- | --- |
| Mean residual | <= 0.050 mm | 0.051-0.080 mm | > 0.080 mm |
| Maximum residual | <= 0.120 mm | 0.121-0.180 mm | > 0.180 mm |
| Target coverage | >= 95% | 90-94% | < 90% |
| Saturated pixels | < 1% | 1-3% | > 3% |
| Temperature drift | <= 3 C | 3-5 C | > 5 C |
| Double surface | None visible | Local seam | Global seam |

## 6. Error catalogue
| Code | Meaning | Likely cause | Correct action | Data class |
| --- | --- | --- | --- | --- |
| E-101 | Target not found | Target outside field of view | Reposition target | Synthetic |
| E-118 | Low contrast | Poor illumination | Increase diffuse light | Synthetic |
| E-204 | Residual too high | Moved target | Repeat calibration | Synthetic |
| E-217 | Inconsistent target pattern | Dirty lens or occlusion | Clean lens, recalibrate, do not restart first | Synthetic |
| E-230 | Temperature drift | Ambient change >3 C | Wait and recalibrate | Synthetic |
| E-315 | Camera sync warning | Cable or timing fault | Inspect cable, preserve log | Synthetic |
| E-402 | Registration seam | Insufficient overlap | Increase overlap | Synthetic |
| E-509 | Export blocked | Invalid mesh topology | Repair mesh before export | Synthetic |
| E-101 | Target not found | Target outside field of view | Reposition target | Synthetic |
| E-118 | Low contrast | Poor illumination | Increase diffuse light | Synthetic |
| E-204 | Residual too high | Moved target | Repeat calibration | Synthetic |
| E-217 | Inconsistent target pattern | Dirty lens or occlusion | Clean lens, recalibrate, do not restart first | Synthetic |
| E-230 | Temperature drift | Ambient change >3 C | Wait and recalibrate | Synthetic |
| E-315 | Camera sync warning | Cable or timing fault | Inspect cable, preserve log | Synthetic |
| E-402 | Registration seam | Insufficient overlap | Increase overlap | Synthetic |
| E-509 | Export blocked | Invalid mesh topology | Repair mesh before export | Synthetic |
| E-101 | Target not found | Target outside field of view | Reposition target | Synthetic |
| E-118 | Low contrast | Poor illumination | Increase diffuse light | Synthetic |
| E-204 | Residual too high | Moved target | Repeat calibration | Synthetic |
| E-217 | Inconsistent target pattern | Dirty lens or occlusion | Clean lens, recalibrate, do not restart first | Synthetic |
| E-230 | Temperature drift | Ambient change >3 C | Wait and recalibrate | Synthetic |
| E-315 | Camera sync warning | Cable or timing fault | Inspect cable, preserve log | Synthetic |
| E-402 | Registration seam | Insufficient overlap | Increase overlap | Synthetic |
| E-509 | Export blocked | Invalid mesh topology | Repair mesh before export | Synthetic |
| E-101 | Target not found | Target outside field of view | Reposition target | Synthetic |
| E-118 | Low contrast | Poor illumination | Increase diffuse light | Synthetic |
| E-204 | Residual too high | Moved target | Repeat calibration | Synthetic |
| E-217 | Inconsistent target pattern | Dirty lens or occlusion | Clean lens, recalibrate, do not restart first | Synthetic |
| E-230 | Temperature drift | Ambient change >3 C | Wait and recalibrate | Synthetic |
| E-315 | Camera sync warning | Cable or timing fault | Inspect cable, preserve log | Synthetic |
| E-402 | Registration seam | Insufficient overlap | Increase overlap | Synthetic |
| E-509 | Export blocked | Invalid mesh topology | Repair mesh before export | Synthetic |

## 7. Error E-217 in detail
Error **E-217** means inconsistent calibration target pattern. Causes include dirty lens, poor illumination, partial occlusion and movement during capture. **Do not restart the scanner immediately**, because restart clears the diagnostic log support may need. Stop measurement, preserve the log, clean the lens with a dry micro-fibre cloth, confirm full target visibility, and recalibrate. If E-217 repeats, export and sanitise the diagnostic log before restart.

## 8. Registration quality
Use sufficient overlap and geometric features. Flat featureless surfaces are ambiguous because many alignments produce similar residuals. Temporary markers may help if they do not damage the surface. Inspect edges, holes, cylinders and planar regions separately; a single global residual can hide local deformation.

| Object type | Main risk | Recommended overlap | Extra check |
| --- | --- | --- | --- |
| Flat plate | Sliding alignment | 40% | Reference markers |
| Cylinder | Axis bias | 35% | Diameter artefact |
| Cast housing | Reflective patches | 45% | Exposure review |
| Thin wall | Edge rounding | 50% | Wall-thickness sample |
| Large machine | Drift accumulation | 40% | Loop closure |
| Flat plate | Sliding alignment | 40% | Reference markers |
| Cylinder | Axis bias | 35% | Diameter artefact |
| Cast housing | Reflective patches | 45% | Exposure review |
| Thin wall | Edge rounding | 50% | Wall-thickness sample |
| Large machine | Drift accumulation | 40% | Loop closure |
| Flat plate | Sliding alignment | 40% | Reference markers |
| Cylinder | Axis bias | 35% | Diameter artefact |
| Cast housing | Reflective patches | 45% | Exposure review |
| Thin wall | Edge rounding | 50% | Wall-thickness sample |
| Large machine | Drift accumulation | 40% | Loop closure |
| Flat plate | Sliding alignment | 40% | Reference markers |
| Cylinder | Axis bias | 35% | Diameter artefact |
| Cast housing | Reflective patches | 45% | Exposure review |
| Thin wall | Edge rounding | 50% | Wall-thickness sample |
| Large machine | Drift accumulation | 40% | Loop closure |
| Flat plate | Sliding alignment | 40% | Reference markers |
| Cylinder | Axis bias | 35% | Diameter artefact |
| Cast housing | Reflective patches | 45% | Exposure review |
| Thin wall | Edge rounding | 50% | Wall-thickness sample |
| Large machine | Drift accumulation | 40% | Loop closure |
| Flat plate | Sliding alignment | 40% | Reference markers |
| Cylinder | Axis bias | 35% | Diameter artefact |
| Cast housing | Reflective patches | 45% | Exposure review |
| Thin wall | Edge rounding | 50% | Wall-thickness sample |
| Large machine | Drift accumulation | 40% | Loop closure |

## 9. Records and audit
Every calibration record contains timestamp, scanner identifier, target identifier, temperature, residual statistics, software version, operator, decision and log hash. Records are append-only. Corrections create a new record referencing the original. Private customer names and site identifiers are removed before external sharing.

## 10. Retrieval test facts
- Blue scanner calibration code: SCAN-PROOF-7429.
- Calibration validity: eight hours.
- Temperature recalibration threshold: more than three degrees Celsius.
- E-217 first action: preserve diagnostic log, clean lens, recalibrate; do not restart first.
- Lens cleaning: dry micro-fibre cloth.
