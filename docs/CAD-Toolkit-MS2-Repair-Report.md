# CAD Toolkit MS-2 | Repair candidate — Coordinator handoff

1 January 2027 · Engineering verification PARTIAL · Native acceptance pending

## Decision and delivery

The PO approved implementation after the separate investigation-only assignment. The accepted CADCLEAN command remains intact. CADREPAIR.lsp adds a source repair command and a host relink command in one file. One confirmation applies the reviewed source plan. A separate Yes authorizes the new host's reference change. This separation keeps each drawing in its own native AutoCAD document and avoids silently modifying any open host or external original.

The ZIP is a complete submission relative to the verified remote main, including the MS-1 Correction payload. Use INTEGRATION-MANIFEST.md to compare the local overlay before any future integration. Existing local files outside that manifest, including LayoutPDF.lsp, must remain untouched. No Git writes or milestone closure. The Engineer has no authority to perform final integration.

- Remote main verified at 04e89a91e1a997ca85593be1428ad7b4c795cd2c.
- Accepted MS-1 Correction package SHA256 a364c8c1aefd12581052e833541351aae2575d149044640c0b5eb1a0335bba42.
- CADCLEAN.lsp SHA256 942ccdca82e60df11a3699e21fb488fa11b093a1defb28542d98f174a8bd5883 unchanged. Contract retained. MS-1 Correction PO usage PASS remains valid.
- CADREPAIR.lsp SHA256 fa6e5bebcabba3962e3626f2c34d17fed4b0b010148bdb35e09012ceaecde83d.

## Engineering choices

The two proposed actions have different evidence. Removing the six remote items changes the modeled XY envelope. Replacing the near-straight arc addresses a possible downstream curve conversion issue. Its contribution to a Revit warning is unproven. Each proposed action appears separately in the dialog with type, layer, handle and location or chord deviation. All are initially selected. Ctrl-click excludes any valid item. Cancel is the default button. Outlier status in MS-1 by itself never triggers an erase.

**Spatial diagnosis.** Derive the 25th and 75th indexed percentiles of direct readable object box centers independently on X and Y. Expand each interval on both sides by the larger of 150,000 mm or three interquartile ranges. Require at least 20 boxes. Propose only POINT locations or fully separated non-associative HATCH boxes beyond an interval. A straddling box is retained. This screening rule is calibrated for this millimetre site and can miss moderately distant items. It can also flag legitimate isolated survey marks on other drawings. It does not establish ownership or design intent. There is no hardcoded drawing name or object handle. No blanket erase of layers, blocks, references or all POINT objects.

**Curve conversion.** Require planar +Z ARC, zero thickness, radius over 16,000,000 mm, chord above 0.1 mm, small sweep and agreement of chord and arc lengths within 0.01 mm. Use stable sagitta h² / (R + sqrt(R² − h²)), where h is half the chord. The deviation ceiling of 0.001 mm is an engineering default, not an Autodesk requirement. The line is created in the same owning space. Preserve endpoints, layer and available line properties and check the new endpoints and owner. Handles, object type and potentially draw order change. A chord does not preserve exact arc tangency.

The supported block case is a direct local static named block, unit absolute scales and a single reference found across local spaces and definitions. Editing that definition only in the new source copy handles the investigated occurrence. Shared blocks, deeper nested definitions, dynamic references and external definition edits are outside the candidate. Do not generalize this implementation to an automatic shared-definition repair.

**Safety.** Require a named saved mm DWG in Model and no reference editor. Skip locked, invisible and specially flagged targets. Reject extension dictionaries, control records and XData except standard ACAD and gradient data on hatches. This screen cannot prove no third-party constraints exist. The new sibling is created before editing, with numeric suffix on collision. Use an exclusive local folder. File checks do not lock the directory. Check active document identity, units and insertion base before destructive work. The optional AUDIT with fixes and PurgeAll are enabled initially and operate on the source copy only. They can change unrelated database records, so deselect the option when preserving unused definitions matters. Regenerate all viewports and Zoom Extents before saving.

The final check compares model counts, missing box count, retained handles, classes, layers and selected primitive bounds, as well as replacement endpoints. This is not a comprehensive DWG equivalence proof. If an operation fails after Save As the partial output can remain active. Close without saving and disregard it. The tool never invokes Save on the original.

**Relink.** The session records the original and repaired paths only on successful source completion. CADRELINK finds one matching direct external definition, requires a single placement, creates a sibling host copy, changes the definition path, reloads and checks the reported path, Xref database availability and insertion transform before saving. It does not detach or bind the original, reposition geometry or select links by display name alone. It writes an absolute path. Use the XREF palette for non-local paths, multiple placements or a lost session pairing.

## Verification evidence

| Gate | Result |
|---|---|
| Baseline and original data | PASS. Prior runtime and contract preserved. Both supplied DWGs unchanged by the offline work. |
| Static and simulated tests | PASS for parsed forms, path/unit/base rejection, existing-name suffix, copy-before-erase sequence, point removal, chord endpoint substitution, shared and scaled block exclusions, host decline, repath and reload order. |
| Real decoded source replay | PARTIAL. Production planning functions received 1,685 direct records with reconstructed bounds. They proposed exactly three POINTs, three HATCHes and one ARC. The predicted final XY span is approximately 301.719 × 148.805 m versus 651.853 × 1,203.349 m originally. The final width uses text anchors. |
| Arc discrimination | PASS in numerical replay. One proposed chord has sagitta 0.00001693 mm. Six other large-radius arcs exceed the 0.001 mm ceiling. |
| MS-1 regressions | PASS in the existing offline adapter. No CADCLEAN source edits. |
| Native AutoCAD 2026 and Revit | BLOCKED in this environment. No native load, DCL interaction, COM erase, audit, save, link or measured output DWG was produced. PO native review pending. |

The offline host and source reader previously returned UNHANDLEDCLASS. The grid reference was unavailable. Model results come from the private MS-2 trace and are not the actual saved output. No claim of file size savings. The test adapter substitutes COM objects, eligibility, ownership and host services. Native metadata, visibility, file locking, fonts, display precision and object enablers can change the proposal set. Tests do not certify the native calls. Raw drawings, private JSON and handles of the project-specific targets are omitted from the runtime and tests.

To replay public synthetic checks from the extracted folder install sexpdata==1.0.2 and run python tests/repair.py and python tests/check.py. The recorded private run additionally used a local fixture derived from the MS-2 decoded records, withheld with the project geometry. Results are in tests/repair-results.txt. The historical docs and tests retain their original scope.

## PO acceptance request

Load CADREPAIR.lsp, run CADREPAIR on the Xref source, review the list and press Repair copy. Close the successful derivative. Load the same LSP in the original host within the same AutoCAD session and run CADRELINK. Confirm the pair and link the resulting _REVIT host in Revit under identical placement. Follow docs/REPAIR.md for the short checklist. Return the F2 results, unchanged original hashes, alignment and link observations. Accept only if intended content and coordinates remain valid. No design decision is blocking this review.
