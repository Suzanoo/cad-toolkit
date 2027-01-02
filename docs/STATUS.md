# CAD Toolkit | Accepted baseline

MS-1 and MS-2 were accepted, integrated and closed. The accepted runtime baseline is `6f1a1baa2cbd152a31893438107f3f4101cebc71` at `cad-clean-repair-ms2-stable`. Windows regression, Git integration, remote verification and runtime identity checks passed as recorded by the PO and Coordinator.

DOC-1 was accepted and closed at `70bcd991de7dba7552551dc3e6800e26b663e9b3`. This is the MS-2A integration base. The stable runtime tag remains unchanged.

**MS-2A · 2027-01-02 · PENDING NATIVE ACCEPTANCE.** [Unit-aware calculations](UNITS.md) passed offline fixtures. Decoded metre reference coverage is PARTIAL. CADRELINK remains simulated only. Integration and closure require separate decisions.

DOC-1 covers documentation, archive paths and private diagnostic exclusions. It does not extend native acceptance to other workflows, FONTFIX, GET_NE or TABLE_NE. Contract adoption remains a separate PO decision. See the [documentation index](README.md).

## Final PO Acceptance - 2027-01-01

- MS-1 Correction: PO native usage PASS.
- MS-2 Correction: PO native AutoCAD and Revit usage PASS.
- Windows regression: PASS before integration.
- Final integration: explicitly authorized by PO.

### Native extents results

| Stage | X span (mm) | Y span (mm) | Z span (mm) |
|---|---:|---:|---:|
| Original | 651853.0 | 1203349.0 | 0 |
| First repair | 651853.0 | 662783.6 | 0 |
| Final correction | 259074.3 | 124490.5 | 0 |

Bounding-box area reduction: approximately 95.9%.

Final correction removed five HATCH objects.
Remaining proposals: 0.
Unreadable boxes: 0.
INSUNITS: 4 (millimetres).
Repaired DWG saved successfully.
Revit usage accepted by PO.

### Acceptance boundaries

- Native acceptance was achieved through two successive repair runs.
- A single corrected run from the original drawing remains unverified.
- Zero remaining proposals is not proof of universal geometry correctness.
- CADRELINK remains native-unverified.
- Native XREF management remains the preferred workflow.
- DWG file size reduction was not achieved.
- Historical engineering limitations remain valid.
- PO usage approval does not convert unperformed tests into PASS.
- Engineering Contract remains proposed pending separate adoption.
- Git integration does not expand the accepted implementation scope.

## Historical submission state

The notes below predate integration. Pending items refer to that submission date. The final results above govern current usage.

Remote main verified at 04e89a91e1a997ca85593be1428ad7b4c795cd2c. MS-1 Correction retains PO native usage PASS. Git integration pending. CADCLEAN and the contract are unchanged.

MS-2 original repair PARTIAL in AutoCAD. Source saved with reduced Y and unchanged X. Original CADRELINK failed. Native XREF path change worked and Revit improved with three marked areas outstanding. The focused correction is submitted with offline checks complete. New AutoCAD and Revit acceptance pending. No acceptance, Git write or milestone closure inferred. Retain LayoutPDF.lsp and unrelated work.

See [submitted report](CAD-Toolkit-MS2-Correction-Report.md) and [quick start](REPAIR.md).

## MS-2A — Final PO Acceptance

Status: PO ACCEPTED.

Native AutoCAD reference drawing: metre-based DWG.
INSUNITS: 6 (m), retained.
Measurements reported in millimetres; no global rescaling.

| Extents (mm) | X | Y | Z |
|---|---:|---:|---:|
| Before | 1048709.5 | 267162.3 | 115200.00 |
| After | 316946.5 | 54515.2 | 115200.00 |

- Five remote HATCH objects removed.
- One ARC converted to LINE.
- Remaining proposals: 0.
- Skipped remote items: 0.
- Unreadable boxes: 0.
- AUDIT: one error found and fixed; zero objects erased by AUDIT.
- File size: 1786625 to 1744798 bytes.
- Repaired DWG saved successfully.
- Product Owner approved final acceptance.

Acceptance boundaries:
- Native execution verified on the metre-based reference drawing.
- Other supported units retain their offline verification status.
- CADRELINK mixed-unit behavior remains native-unverified.
- No independent coordinate comparison or Revit execution log was supplied.
- Previous milestone acceptance boundaries remain valid.
- Engineering Contract adoption remains separate.
