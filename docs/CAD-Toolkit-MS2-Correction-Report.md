# CAD Toolkit MS-2 | Focused correction and Revit preparation

1 January 2027 · Coordinator review copy · Corrected native acceptance pending

## Executive decision

Run the corrected CADREPAIR on the Xref source and use native XREF to point a host copy at the result. CADRELINK is optional. The corrected plan covers five isolated hatch records, including two that could never qualify under the previous distance threshold. The previous overall envelope cannot be explained by the three marked areas alone. One small hatch farther north still controls the AutoCAD top edge.

On the supplied original data, the offline proposal is eight removals (five hatches and three points) and one chord. The modeled XY span after all proposals is approximately **301.719 × 124.491 m**. The right side uses a text anchor and the grid source remains unavailable. Neither this estimate nor a particular file size is the acceptance gate. Keep valid items by deselecting them. The goal is a coordinated Revit link with the marked residuals resolved.

### Authority and baseline

Read-only GitHub main verified at 04e89a91e1a997ca85593be1428ad7b4c795cd2c. The actual MS-2 ZIP SHA256 was 5919806c55e17827c9185d764e68eb7f2412856a08128d0a1369f6d648835ac0. Its extracted payload matched the working reference. The previous repair runtime began fa6e5beb. Corrected runtime SHA256 is 5e5420da0a383a69d992308d56a152777ec28c6d58768383b4540526c67d5a72.

Reviewed the engineering contract, work compact, current authorization, original repair and investigation records, archived scripts, command excerpts and previous native screenshots. Verified CADCLEAN against the MS-1 Correction archive at SHA256 942ccdca82e60df11a3699e21fb488fa11b093a1defb28542d98f174a8bd5883. MS-1 PO usage PASS stands. This package is complete. Manifest compares both remote and local submission states. No remote writes, unrelated local changes or closure. Keep LayoutPDF.lsp.

## P1 | Reconcile the partial result

| Evidence | X × Y × Z, mm | Interpretation |
|---|---|---|
| PO AutoCAD before | 651853.0 × 1203349.0 × 0 | Original displayed source span |
| PO AutoCAD after original MS-2 | 651853.0 × 662783.6 × 0 | Saved with three removals, one chord, units 4, zero unreadable boxes. 538641 → 570201 bytes |
| Model omitting only three low points | 651853.047 × 662783.575 | Matches the observed output to its displayed precision. Strong evidence for the three-point explanation |
| Earlier six-record model | ≈301718.666 × 148805.053 | Two nearer repeated wall fills were still present |
| Corrected eight-record model | ≈301718.666 × 124490.506 | Removes the two nearer remote fills too. A retained curb point now sets high Y. Actual native text width may differ |

The partial native result cut Y by about 44.9% and left X unchanged. The native input size differs from the 534168-byte source available here. The repaired DWG itself was unavailable. Equal spans and the count are corroboration, not an erase log. In both the earlier code and current code the preview is a host box estimate, not a rendered Revit viewport.

**Image reconciliation.** In the 493 × 313 result, blue segments are at about (114,74), (338,74), (114,176.5) and (114,194) pixels. The lower circle surrounds **two** segments. The source contains four translated copies of the same 21-edge wall hatch boundary. Their upper pair is 463.049 m apart horizontally. Using that pair to set the horizontal scale, a common scale and inverted image Y predict the two lower centers near rows 176.8 and 194.5. This is strong spatial agreement without native element IDs. The small concrete cap is about 310 m above the upper pair, projecting above the crop. It is a separate AutoCAD edge contributor. The existing-tree circle on the left and eight other POINTs remain. No handle or project coordinate is encoded in the runtime.

**Why the old plan fell short.** The three distant hatches passed the old modeled distance screen. The old native code also required an exact COM class string, its association property, visibility and a generic veto for DXF control groups 102/360 and unlisted XData. The original replay replaced eligibility with a permissive mock. The submitted log did not record individual rejections or user selection. It cannot distinguish those paths conclusively. The two nearer hatches were only about 32 and 68 m above the upper quartile at their lower boundaries, below the original minimum 150 m gap. That omission is deterministic. The original six-record plan would still miss both lower marks.

**Correction.** Direct HATCH identity now comes from DXF type, with a separate gate using DXF 71 = 0 [1]. Ordinary extension or control records are no longer treated as proof of associativity. The gate rejects unknown association, locked layers and XData outside ACAD and standard gradient color keys. Visibility alone is not a hatch veto. A reviewable copy can omit a hidden, non-associative residual. Control records may still describe application relationships, so review needed work before applying. Eligibility, ModelSpace ownership, layer and box stability within 0.01 mm are rechecked. Native entdel targets exactly the confirmed main entity. Readback and subsequent model count, retained identity and selected primitive bounds checks precede final saving.

The primary fence is unchanged for distant points and hatches. With at least 20 readable centers it expands each quartile interval by the greater of three interquartile ranges and 150 m. The additional hatch screen uses at least 100 centers and a 1st–99th percentile band with a margin of max(5 m, 20% of that span). A moderate candidate must lie entirely outside this band on at least one axis and have another outlying hatch on the same layer with all box dimensions within 0.1 mm. Matching boxes suggest a repeated pattern, not equal geometry. The comparison pool can include a protected peer. A unique moderate outlier is retained. This rule is translation invariant. Multisite or repeated legitimate details can still qualify. Do not issue a derivative with required objects omitted. Keep valid items, or correct the actual source against verified boundaries before issuing.

The list distinguishes remote and satellite hatches. F2 now reports proposals, skipped range candidates and reasons, applied handles, measured before/after, hatch count and residual proposals after regeneration. No automatic second deletion pass. AUDIT with fixes and PurgeAll are optional and off by default. Neither is needed to apply geometry edits. No automatic movement, flattening, detach or layer-wide deletion.

## P2 | Geometry coverage matrix

C = accepted CADCLEAN. R = corrected CADREPAIR. Bounding-box detection depends on a readable object box. C highlights a placement and marks estimated nested bounds. Occurrence localization does not certify that every hidden child can be rendered. Prior native evidence applies to earlier builds only.

| Type | Detection | Localization | Implemented repair | Preservation | Limitation | Verification |
|---|---|---|---|---|---|---|
| POINT | C bounds, R actual location | Handle and XY, inspect PDMODE | R far group or C selective | Other markers, units | Symbol may be invisible. Survey points need judgment | Prior result consistent, offline replay |
| LINE | C edge or distance | Owner and ends via Properties | C direct erase only | R checks retained bounds | No automatic trim of long crossing lines | MS-1 native fixture and adapter |
| LWPOLYLINE / POLYLINE | C bounds | Path and parent | C eligible lightweight only | Heavy and 3D polylines retained | No bulge or width rewrite | Static, decoded bounds |
| ARC | C bounds, R radius, sweep and chord | Handle and direct parent | R eligible short arc to LINE, C direct erase | Endpoints, available style, owner | Tangency, type and handle change | Prior one native conversion, offline accuracy |
| CIRCLE | C box | Center via native inspection | C direct erase only | R preserves tree circle | Large radius is not a defect by itself | Prior trace and static |
| ELLIPSE / SPLINE | C boxes | Row and owner | C eligible ellipse only | No spline conversion | Curve approximations in offline data | Static and analytical |
| HATCH | C boxes, R two distance screens | Handle, layer, XY, F2 | R reviewed direct non-associative omission | No boundary edits, associated hatch held | Companion matching heuristic, custom data and missing boxes | Corrected adapter and partial replay only |
| TEXT / MTEXT | C native boxes | Row and layer | C eligible direct erase | R keeps labels | Font metrics can control X. DEFPOINTS is not a deletion rule | Anchor estimate only |
| DIMENSION | C inspect where readable | Native owner | No R edit | Dependencies retained | Anonymous display geometry not diagnosed fully | Static |
| BLOCK / INSERT | C placement and local hierarchy | Owner path and Show owner | C confirmed eligible whole placement, R only eligible ARC in unique local block | Shared definitions held by R | Insertion/base offset, rotation and scaling affect bounds | Earlier PO usage and simulation |
| Nested blocks | C composed transforms to depth limit | Owner highlight, leaf box | No automatic deep definition repair | No shared-child erase | Parent boxes can overstate visible extents. C caps at 30000 | Previous simulation and trace |
| XREF | C host box and status hints | Placement, inspect source separately | Native XREF preferred, optional CADRELINK, C placement erase | New host copy, reference transform checked | XCLIP and unresolved dependencies prevent full attribution | PO native manual success, corrected relink simulated |
| 3D solids, faces, meshes | C readable XYZ boxes | Parent and Properties | No R edit | Elevations retained | No volumetric analysis or Z correction | Static |
| Proxies / unsupported | C inspect or unreadable, R missing-box count | Host if accessible | None | No targeted rewrite | Object enabler may be needed. Unreadable COM properties can stop scan | Static only |

The arc gate retains the 0.001 mm sagitta limit, positive Z normal, zero thickness, near-unit local placement magnitude, short sweep and unique named direct block conditions. The private replay selected one chord with about 0.00001693 mm deviation. Long or giant geometry that intersects the main band, valid survey positions, arbitrary Z outliers and deeper nested repairs are intentionally not automatically changed.

## P3 | Native DWG preparation

| Operation | Recommendation for this 2D link | Purpose and consequence | Where |
|---|---|---|---|
| Verify units, WCS, INSBASE, transform, Xref paths | Required | Preserve placement and orientation. Confirm grid and dependencies before trusting a link | Native and R guards |
| Targeted source copy | Required here | Changes confirmed geometry only in the coordination derivative | R |
| REGENALL and ZOOM Extents | Required verification | Regenerates display and updates view and limits. Does not erase actual outliers | R before save |
| XREF change path and reload | Required for referenced content | Repoints host dependency without changing source geometry. Confirm the same placement | Native preferred, optional R |
| LAYON / LAYTHW / UNISOLATEOBJECTS | Conditional | Expose off, frozen or isolated objects on a copy. Restore visibility, do not issue indiscriminately | Manual [5,8,9] |
| AUDIT / RECOVER | Conditional | Check or repair database faults. RECOVER for opening issues. Can change records, not a distance filter | AUDIT opt-in, RECOVER manual |
| PURGE / -PURGE | Conditional | Remove unused definitions or specific unused data. May change reusable resources, not placed geometry | PurgeAll opt-in or selective manual |
| BEDIT / REFEDIT | Conditional | Correct confirmed definition defects. Can affect every occurrence or write into an external source | Manual isolated copy |
| WBLOCK selected objects | Conditional fallback | Export only intended content. World UCS and verified base, units and attachments needed. Can lose layouts or bring nested children | Manual |
| XCLIP | Conditional visual aid only | Clips display while source geometry remains. No claim it shrinks the Revit box | Manual |
| OVERKILL | Not recommended by default | Deletes or combines coincident objects and can alter intended separate lines. Remote copies are not coincident | Manual only [3] |
| FLATTEN | Not recommended here | Projects geometry, potentially losing elevation and object detail. Reported Z is zero | Manual only for an intentional 2D projection [4] |
| Move everything to zero, explode, bind or detach all | Not recommended | Risks coordinate and relationship loss without addressing spread | Excluded |

Revit can display nested DWG references. Layer choices and reload policy matter. Use explicit mm and the established coordinate workflow. Do not let Center-to-Center move the comparison as the bounding box changes. Distance from the internal origin and the width of the drawing are different measures. Check both. The screenshot alone does not indicate a 16 km radius violation.

## P4 | Cross-document reliability

The old command required a blackboard pair plus two successful findfile checks before inspecting any host placement. Its single error message covered all three failures. The original source command cleared that pair on every new source run. The blackboard is shared across documents [2], so switching documents alone is not proof of a reset. The exact failed operand was not logged. A separate generic preflight message also combined saved state, Model tab, units, pending edits and editor state.

The replacement uses no blackboard. Select one direct host Xref and choose an existing replacement DWG. Confirm the displayed pair. A new host is created, the absolute path is changed and loaded, and placement pose, path and Xref database are checked. Shared placements are refused. This does not prove the selected file is the correct revision. New preflight messages identify the specific condition. Native XREF remains the shortest demonstrated route and is independent of this optional command.

## Verification and PO acceptance

- **PASS, static and simulated.** Tests exercise eligibility, ordinary control metadata, rejection for associations, locks and unknown data, repeated and unmatched hatches, translated coordinates, protected geometry, endpoint and ownership paths, changed-box rejection, copy-before-erase, no state dependency and optional host decline/confirm. MS-1 adapter rerun. Syntax checks and simulations do not execute Autodesk code.
- **PARTIAL, private replay.** The previous source reconstruction represents 1,685 direct records. The test harness maps decoded flags and XData into a mock DXF gate. It injects control metadata to exercise the old restriction. Extracted boxes use mathematical geometry and text anchors. Simulating the observed three low-point omissions and one arc change left five hatch proposals. The modeled complete result had no remaining eligible proposals. Zero proposals is not a proof of an empty margin.
- **Prior native evidence.** AutoCAD saved one partial source. Revit improved through manual native repathing. Old automated relink failed. No original DWG bytes changed during this work.
- **BLOCKED here / PENDING native acceptance.** No AutoCAD or Revit executable, repaired source or grid DWG available. No new native save, reopen, UI, reference resolution, rendered image or file-size claim. Private decoded inputs are excluded. Run python tests/repair.py and python tests/check.py with sexpdata 1.0.2 for synthetic checks. See tests/repair-results.txt. Historical evidence is retained separately.

**One final run:** APPLOAD the replacement CADREPAIR.lsp in the original source, run CADREPAIR, review the list and choose Repair copy. Open the saved derivative to verify it. In a host copy use XREF to change just that reference to the new file and reload. Link the updated host into Revit with the same positioning. Accept when the three marked areas are clear of unnecessary geometry, intended lines and grid remain, coordinates and known length agree, and the link reloads without an extent issue. No separate A/B exercise or CADRELINK trial is required for this outcome.

## Autodesk references

1. [HATCH (DXF)](https://help.autodesk.com/cloudhelp/2024/ENU/AutoCAD-DXF/files/GUID-C6C71CED-CE0F-4184-82A5-07AD6241F15B.htm)
2. [AutoCAD MEP 2026 Help | To set and retrieve variables in the blackboard namespace (AutoLISP) | Autodesk](https://help.autodesk.com/view/BLDSYS/2026/ENU/?guid=GUID-4E317058-1E6A-45E2-A9BE-71D63D2D0A33)
3. [AutoCAD 2026 Help | OVERKILL (Command) | Autodesk](https://help.autodesk.com/view/ACD/2026/ENU/?guid=GUID-44B9ECFC-752C-4CC5-9DA3-84DBF3B17CA6)
4. [FLATTEN (Express Tool)](https://help.autodesk.com/cloudhelp/2021/ENU/AutoCAD-Core/files/GUID-84039380-7A83-4969-9465-73C6C8784C1E.htm)
5. [AutoCAD 2025 Help | LAYTHW (Command) | Autodesk](https://help.autodesk.com/view/ACD/2025/ENU/index.html?guid=GUID-8590F14F-49DE-40B1-AC90-44EB49ECC9AE)
6. [Import and Link Options](https://help.autodesk.com/cloudhelp/2026/ENU/Revit-Model/files/GUID-D184A004-D0BF-44D1-9C02-99480B129CAD.htm)
7. [To Work With Xref Paths](https://help.autodesk.com/cloudhelp/2027/ENG/AutoCAD-Core/files/GUID-97F90017-E17A-4209-A6BD-1E205BF892E1.htm)
8. [AutoCAD 2027 Help | UNISOLATEOBJECTS (Command) | Autodesk](https://help.autodesk.com/view/ACD/2027/ENU/?guid=GUID-B21B3F6C-7F67-465A-A97E-5E8ADC87B6D4)
9. [LAYON](https://help.autodesk.com/view//ACD/2027/ENU/?guid=GUID-575562DA-547E-4247-8616-2F6684838B77)

Additional references from the prior investigation, retained for the preparation and positioning guidance:

- [PDMODE (System Variable)](https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-82F9BB52-D026-4D6A-ABA6-BF29641F459B.htm)
- [AutoCAD 2025 Help | EXTMIN (System Variable) | Autodesk](https://help.autodesk.com/view/ACD/2025/ENU/index.html?guid=GUID-F37FCEB8-FD86-4E8A-9DB3-A5163B2C0AE0)
- [AutoCAD 2026 Help | REGENALL (Command) | Autodesk](https://help.autodesk.com/view/ACD/2026/ENU/index.html?guid=GUID-27B2FFB6-BC98-43F2-AE8B-332E9C547CA9)
- [AutoCAD 2025 Help | ZOOM (Command) | Autodesk](https://help.autodesk.com/view/ACD/2025/ENU/?guid=GUID-66E7DB72-B2A7-4166-9970-9E19CC06F739)
- [About Clipping External References and Blocks](https://help.autodesk.com/cloudhelp/2024/ENU/AutoCAD-LT-MAC/files/GUID-9F1E20F5-9DD3-4DEF-89FA-5D1DFD0A4093.htm)
- [Optimizing drawing files in AutoCAD with Purge, Audit & Recover](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Optimizing-the-AutoCAD-drawing-file-Purge-Audit-Recover.html)
- [REFEDIT (Command)](https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-2DF3CF4E-63AC-45DF-8E8E-E6912215EEFF.htm)
- [AutoCAD 2027 Help | BEDIT (Command) | Autodesk](https://help.autodesk.com/view/ACD/2027/ENU/?caas=caas%2Fdocumentation%2FCIV3D%2F2014%2FENU%2FfilesACD%2FGUID-D57D4195-72FC-4FA5-B9F4-E021291D808C-htm.html)
- [How to export objects to a drawing file with WBLOCK command in AutoCAD](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Export-Objects-to-Drawing-File-with-WBLOCK-Command.html)
- [About Importing vs. Linking for Xrefs](https://help.autodesk.com/cloudhelp/2024/ENU/Revit-Model/files/GUID-66C3F390-8878-4977-9614-8EF4825D420C.htm)
- [Import and Link Options](https://help.autodesk.com/cloudhelp/2026/ENU/Revit-Model/files/GUID-D184A004-D0BF-44D1-9C02-99480B129CAD.htm)
- [About the Maximum Distance Limit](https://help.autodesk.com/cloudhelp/2026/ENU/Revit-Model/files/GUID-3F79BF5A-F051-49F3-951E-D3E86F51BECC.htm)
- [Geometry in the File Has Extents Greater Than 20 Miles (33km)](https://help.autodesk.com/cloudhelp/2026/ENU/Revit-Troubleshooting/files/GUID-D30C39FF-3A53-47DE-8E9E-11B2AB808A07.htm)
- [Link a DWG File and Acquire Its Coordinates](https://help.autodesk.com/cloudhelp/2026/ENU/Revit-Model/files/GUID-77BBFD78-8389-4FD4-8C95-929D92AAC590.htm)
