# CAD Toolkit MS-1 | First usable DWG cleanup tool

1 January 2027 · Engineer submission for Coordinator review · Engineering verification PARTIAL · PO native acceptance pending

## What to try

Extract CAD-Toolkit-MS1-Submission.zip. In full Windows AutoCAD load CADCLEAN.lsp with APPLOAD, open a saved drawing in Model and run CADCLEAN. Choose a new sibling name. Review Outliers & edges, Hidden & locked and Blocks & nested. Locate or Reveal one occurrence. Only after checking the path, choose Remove one and explicitly answer Yes. Save copy and inspect F2. For first use, follow docs/NATIVE.md with the supplied blank-drawing fixture before using project copies. The bilingual quick start is in docs/CADCLEAN.md.

This candidate targets selective cleanup. The only erase action applies to one eligible placement per confirmation. It does not promise smaller output or a successful Revit link. The unverified desktop path is the main open risk.

## Baseline, authority and scope

GitHub main verified at 04e89a91e1a997ca85593be1428ad7b4c795cd2c at start and again before packaging. The initial commit lists nine paths. No path collision identified. Reviewed README.md, FONT_DOCTOR.lsp, GET_NE.lsp, TABLE_NE.lsp, the historical cleanup_v.scr, dwg_audit_report.lsp, revit_clean.lsp and run_revit_clean.scr under archieve, and the current investigation report. The archived audit uses a fixed drawing-unit threshold. The other experiments include bulk editing and QSAVE. MS-1 reuses the APPLOAD workflow while isolating changes to a fresh working copy. No original tool or global settings file was edited.

Governance reviewed against Mapper docs/ENGINEERING.md and docs/mapping/CONTRACTS.md, Progress Studio docs/COORDINATOR_CONTRACT.md, docs/ENGINEER_CONTRACT.md and docs/ENGINEER_WORKFLOW.md, Revit Toolkit docs/ENGINEERING.md, OKD README.md and docs/README.md and docs/DEVELOPMENT.md. The proposed single engineering contract separates PO acceptance, Coordinator integration and Engineer evidence. The current assignment supersedes the earlier proposed read-only scope and optional work boundary. No Git write, production release, PO acceptance or closure performed.

## Implementation decisions

- One ASCII AutoLISP file creates DCL in a temporary location and releases it on exit. Windows ActiveX supplies native ModelSpace, block collections, layer properties, bounds and Save As. A separate compiled add-in is unnecessary for this trial. Loading and running require no decoder or network service.
- A named local drawing, Model tab and no pending object/database variable changes are required. The picker requires a new name in the original folder to retain relative Xref paths. Save As switches the active document. Recheck active path, units, insertion base and restoration status before destructive actions and final save. Existing target names are refused. The preflight is not an atomic filesystem lock. Use exclusive local access.
- The scanner enumerates native top-level objects and recursively follows local insert instances. Each occurrence carries ancestry, handles, layer, state and world bounds. Transform all eight corners from the definition box using base point, signed scale, rotation and OCS axes, composing inner to outer. This is conservative for rotated curves. It is not an exact rendered silhouette. The yellow outline and owner highlight help distinguish repeated placements.
- The overall envelope uses readable top-level boxes only. With at least five such boxes, find the coordinate-wise upper median of their centers. Score each box by the largest of its diagonal and distances from that center to its two opposite min/max corners. Flag scores above five times the upper median top-level score, with a small numerical floor. Mark bounding edges separately. Uniform survey offsets are intentionally not a deletion rule. Multiple clusters, repeated points and broad site boundaries can defeat the heuristic. Search and the full list remain available.
- Reveal temporarily turns on and thaws local layers along the path and attempts visibility for supported direct primitives. It records prior values, restores in reverse, checks readback and inhibits saving if restoration remains pending. Zoom Previous is best effort. No unlocking or definition editing. Layer changes can temporarily expose unrelated content. Inspect-only fallback covers inaccessible geometry.
- Removal is restricted to direct, readable, eligible ModelSpace objects with unchanged ownership checks, no recorded protection or protected descendant and a usable box. Supported candidate types are LINE, ARC, CIRCLE, POINT, LWPOLYLINE, ELLIPSE, TEXT, MTEXT and simple INSERT. Reject hidden, locked, nested, external, dynamic, attributed, flagged and unsupported cases. Metadata checks include XData, control records and extension references. This conservative screen cannot prove semantic independence. The selected top-level INSERT removes that entire placement. All sibling placements and definitions are retained. Re-scan after successful erase. Scan errors or the 30,000 occurrence cap disable removal. Depth 16, cycles and multi-inserts stop the affected branch.
- Save copy regenerates and rescans before saving. Exit unsaved leaves the working file active with edits in memory. Close it without saving to discard. No automatic AUDIT repair, PURGE, OVERKILL, flattening, coordinate changes, Xref binding or shared-child removal.

## Evidence and limitations

Executed in Linux with Python 3.12.16, sexpdata 1.0.2, Node 24.24.0 and @mlightcad/libredwg-web 0.10.5. Runtime SHA256 fc5c877292fabdd2cfa68bed5d26b7150f19c4a14aa766266f0354f66618db71. The adapter parses production forms and evaluates selected scanning, transformation, classification, removal and restoration logic with substitute CAD objects. It does not run AutoCAD, render DCL or validate COM behavior.

| Gate | Result | Evidence |
|---|---|---|
| Baseline and existing commands | PASS, static | Additions only. Existing command sources absent from overlay. One new public runtime command. Native regression pending. |
| Lisp structure and DCL wiring | PASS, static | 42 top-level functions, paired form parsing, one erase site, dialog key references and brace checks. Fixture parsed separately. |
| Placement and classification | PASS, simulated | Rotated, mirrored, scaled nested geometry under two parents with a nonzero definition origin. Expected XY boxes 101–104 and 201–204 with Y 16–18. Remote Z flagged. |
| Removal controls | PASS, simulated | Decline, nested, protected, locked, hidden, unresolved, wrong owner, same source, unit mismatch, incomplete scan and failed restore guarded. One confirmed test line removed. Other simulated records unchanged. |
| Reveal recovery | PASS, simulated | Freeze, LayerOn and Visible changes reversed. Failed writeback kept the save interlock active. |
| Reference host | PARTIAL | AC1032, 308,010 bytes. Before and after read-only decode identical SHA256 and bytes. Repeated JSON decode matched prior scratch data. Code 4 UNHANDLEDCLASS persists. Model replay 302 direct including 55 inserts, 399 nested, 701 occurrences, max depth three. Two external placements protected. |
| Xref source inspection | BLOCKED | Both external files unavailable. Block flags indicate dependencies, actual native resolution status unconfirmed. No external geometry inferred. |
| AutoCAD execution, output DWG, Revit Link CAD | BLOCKED in engineering environment | Neither Autodesk host installed. No desktop execution, save/reopen or Revit result claimed. |
| PO gates | PENDING NATIVE ACCEPTANCE | See docs/NATIVE.md. No waiver or closure. |

No unresolved failing assertion in the executed checks. A desktop failure remains possible. The supplied DWG was never rewritten. The native tool uses AutoCAD's own database instead of the incomplete converter. Compare actual status in the XREF palette. Local flags can be stale and do not prove loading. Tested data excludes paper-space attribution as model geometry. The replay substitutes sampled points for native bounds, so it cannot establish true distances or validate highlighting.

| Measurement | Before | After |
|---|---|---|
| Supplied file, read-only verification | 308,010 bytes | 308,010 bytes, unchanged |
| Historical saved header XY span | about 2,407 × 2,530 m | No cleaned DWG produced in Linux |
| Simulated selective erase, Z span | 10,001 drawing units | 1 drawing unit |
| Native copy size, geometry, INSUNITS, INSBASE, grid and link | Measure in AutoCAD/Revit | Pending reopen and comparison |

The earlier host point sample near 209 × 82 m excluded three optional origin fields and both external sources. It is not a cleaned result. The 600 m difference in Xref Y insertion values alone does not prove a defect. Do not remove a valid grid to reduce extents.

## Verification replay

Run python -m pip install sexpdata==1.0.2 and python tests/check.py from the extracted folder. For private reference replay, copy both tests/decode.mjs and the extracted package to a private scratch area outside the repository. Place decode.mjs at the scratch root. There run npm install --ignore-scripts @mlightcad/libredwg-web@0.10.5 and node decode.mjs "path-to-private-host.dwg" followed by python package/tests/check.py private-db.json, adjusting the package folder name. Never submit the private JSON or drawing. The decoder refuses an existing output. See tests/results.txt for the observed aggregate results.

## Review recommendation

Proceed to controlled native review, starting with tests/NativeFixture.lsp. Validate actual dialog behavior, owner identity, bounding boxes, visibility restoration, protected states, file format and final save/reopen. The coverage boundary excludes per-viewport visibility, persistent isolation, exact clipping, masks, non-displayed dynamic states, attribute subentities, unused definitions and custom proxy internals. Large drawings and slow COM calls may affect responsiveness. Inspect externally referenced drawings independently with their owners. Do not integrate until the Coordinator reviews results and the PO explicitly approves the applicable actions. No new milestone requested.
