# MS-2A | Calculation units

[Operating guide](REPAIR.md) · [Test procedure](../tests/README.md) · [Acceptance boundaries](STATUS.md)

Each invocation of CADREPAIR or CADRELINK reads INSUNITS once to establish its calculation context. The code is checked again before Save As and at copy guards. Accept only integer codes from the [AutoCAD 2026 INSUNITS table](https://help.autodesk.com/view/ACD/2026/ENU/index.html?guid=GUID-A58A87BB-482B-4042-A00A-EEF55A2B4FD8).

| Codes in order | Drawing units in order |
|---|---|
| 1–3 | inch, foot, mile |
| 4–7 | mm, cm, m, km |
| 8–10 | microinch, mil, yard |
| 11–13 | angstrom, nanometre, micrometre |
| 14–17 | decimetre, decametre, hectometre, gigametre |
| 18–20 | astronomical unit, light-year, parsec |
| 21–24 | US survey foot, inch, yard, mile |

The survey foot is 1200/3937 metres. International feet use 304.8 mm. Treat zero or unrecognized codes as unknown. Display format, MEASUREMENT, INSUNITSDEFSOURCE and the observed magnitude of coordinates cannot establish drawing intent. A valid but incorrect code needs author review.

## Invariants

For factor F in mm per drawing unit, divide physical thresholds by F. Multiply only lengths and coordinates destined for mm display by F. Points, object boxes, insertion base, original chord endpoints and all edits stay in drawing units. A factor of 1 preserves the MS-2 numeric rules.

| Check | Physical value in mm |
|---|---|
| Broad and dense fences, minimum gaps | 150000 and 5000 |
| Similar HATCH size and pre-erase box stability | 0.1 and 0.01 |
| ARC radius and chord floors, strict | 16000000 and 0.1 |
| Sagitta and arc-length difference ceilings | 0.001 and 0.01 |
| Thickness, base, arc data/endpoints, retained box tolerances | 1e-9, 1e-7, 1e-6, 1e-5 |
| Xref insertion point tolerance | 1e-8 |

Quantiles, count cutoffs, angular and scale tests, normals, curve ratios and metadata gates remain dimensionless. Block correction still requires a unique eligible direct unit-scale occurrence. The host transform governs effective model length. Shared or scaled definitions remain excluded. No nested or external editing.

CADRELINK compares the original [Block.Units](https://help.autodesk.com/cloudhelp/2024/ENU/AutoCAD-ActiveX-Reference/files/GUID-19E4BDA0-CFA2-419D-A9F3-4AA1AF709EA7.htm) with the reloaded definition in the copy independently of host units. The insertion, orientation, scale, path and database must verify. This cannot independently validate the incoming DWG header or detect stale cached metadata. Use native XREF when uncertain. Discard an incomplete sibling on failure.

Very small geometry, huge offsets and astronomical units remain subject to floating-point precision and native CAD kernel limits. Unit mapping and simulated equivalence are tested separately from native feasibility. No change to CADCLEAN reporting or prior historical evidence.
