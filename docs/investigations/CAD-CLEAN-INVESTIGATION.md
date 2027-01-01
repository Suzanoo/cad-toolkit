# Clean DWG for Revit — investigation and design review

1 January 2027 · Investigation only · Native verification pending

## Decision brief

Start with a read-only locator in AutoCAD. The strongest lead is a mismatch between saved drawing bounds and sampled host geometry. Two external references remain unexamined. Do not delete either reference, move the drawing or classify the file as defective on this evidence. First establish which content changes the extents and whether the same change affects a Revit link.

## Repository evidence

GitHub main verified at [04e89a9](https://github.com/Suzanoo/cad-toolkit/commit/04e89a91e1a997ca85593be1428ad7b4c795cd2c) (initial commit). Reviewed the README, ignore rules, active Lisp sources and all four archived files. The README ends inside the survey XData example. No separate Engineering Contract, Work Compact, AGENTS.md or engineering guide was identified in this baseline. The assignment and supplied project instructions govern this review. No cross-project rules assumed.

Preserve APPLOAD simplicity, FONTFIX style choices, GET_NE survey markers and SURVEY_NE_DATA, TABLE_NE attribute handling, tables and coordinates. No runtime changes or archive execution.

| Historical file under archieve/ | Useful lesson and limitation |
|---|---|
| dwg_audit_report.lsp | AUDITREPORT inventories layers, references and entity types, samples Z and checks EXTMIN/MAX. Its 100,000 drawing-unit test trips at just 100 m in a millimetre file. Selection counts and sample points do not attribute bounds to transformed nested instances. |
| cleanup_v.scr | AUDIT repair, purge, OVERKILL and QSAVE combine changes and overwrite the current file. No causal comparison. |
| revit_clean.lsp | REVITCLEAN also attempts Model-space deletion by exact ObjectName, including hatches and wipeouts. Subclasses can escape matching. Removing masks can expose unwanted lines. No per-item review before saving. |
| run_revit_clean.scr | Machine-specific load path split across lines. Portability and execution unverified. |

## Private reference drawing — aggregate evidence only

One supplied host, 308,010 bytes, AC1032. No drawing, identifying reference paths, object handles, absolute survey points, screenshots or raw dumps included. GDAL/libopencad 0.3.4 rejected this version. A local read with @mlightcad/libredwg-web 0.10.5 returned code 4 (UNHANDLEDCLASS) and produced a partial database. All counts below describe this decode. Missing records cannot be ruled out. This warning alone does not establish corruption.

| Check | Observed | Interpretation |
|---|---|---|
| Header | INSUNITS 4 (mm), nonzero INSBASE. Saved XY span about 2,407 × 2,530 m, negligible saved Z spread. | Verify units and placement independently. Base point and extents serve different purposes. |
| Ownership | 357 top-level records. Model owner has 302, including 187 texts, 55 inserts, 37 leaders, 20 lightweight polylines and one each of line, circle and dimension. Other owners account for 55 including 36 viewports. | Keep layouts separate. A global selection would mix purposes. |
| Visibility | 128 decoded layers, none reported globally off, frozen or locked. All 302 model records report visible. | No positive evidence for a global layer issue. Viewport freezes, isolation, clipping, masks, dynamic states and external layers remain open. Locked does not mean hidden. |
| References | 36 block records including two external definitions with relative paths and one model placement each. Both have unit X scale and zero rotation. Their Y placements differ by 600 m. | First items to inspect. A displaced insertion may compensate for source coordinates. Neither source was available in the supplied set or found by exact filename search. Their native load status and geometry are unknown. |
| Reuse | One local definition has 42 direct placements. A separate model path reaches three insert levels, including seven inserts in the intermediate definition. | Show each occurrence and the impact of editing a shared definition. Nesting itself is normal. |

### Spatial cross-check

Matched model ownership to the model block record. Walked local inserts recursively, subtracting each base point, applying XY scale and rotation, then translating into the parent frame. Traversed inserts were single placements with positive world Z normals. Skipped external contents. Sampled vertices, centers and point fields. Of 1,551 samples, 566 were direct and 985 nested. Three origin values came from two text end fields and one dimension insertion field. Retaining them gives roughly 209 × 307 m. Excluding those three for sensitivity only gives roughly 209 × 82 m. Neither result approaches the saved span.

This is a point sample, not a regenerated bounding box. Optional fields may be defaults. Text outlines, radii, bulges, display transforms, unsupported classes and external geometry may change actual bounds. Never erase an object because an optional point is zero. No individual remote entity was proven responsible.

[Autodesk Revit 2026 — maximum distance](https://help.autodesk.com/cloudhelp/2026/ENU/Revit-Model/files/GUID-3F79BF5A-F051-49F3-951E-D3E86F51BECC.htm) specifies a 16 km radius from the internal origin including linked geometry. The saved span alone does not establish a violation. At declared units the decoded header extrema are within about 3.1 km of DWG zero even at the far bounding corner. Revit placement, units and internal origin still need verification. A small object far from the intended work area can disrupt framing well inside that radius.

## How to isolate the cause

Use disposable local copies with identical relative folder structure. Record initial state before changing reference availability. Keep evidence private.

1. Obtain both referenced sources and their dependencies. Record AutoCAD version, reference status and hierarchy, Model UCS/WCS, units, base point, two known grid intersections and a known length. Capture initial bounds, Zoom Extents and actual Revit warning or framing with link settings.
2. Regenerate all views, zoom to model extents and remeasure. A change without edits suggests cached bounds. If a reference is missing, mark the result incomplete. Do not interpret an empty decoded definition as an empty drawing.
3. Compare both loaded, first only, second only and neither using temporary unload on separate copies. Hold units and placement fixed. Compare each edge and Z, then restore both and reproduce. If one reference drives an edge, inspect that source recursively with its placement transform. Compare clip-on and clip-off in isolation. Check intended grid alignment before judging the offset.
4. If the host alone remains wide, rank top-level bounds by edge contribution. Follow each owning insert to the leaf, comparing transformed child bounds with parent bounds. Check long crossing entities, text alignment, remote Z, proxies and unused definitions separately. Verify any candidate by isolating it and repeating the comparison. Coincident outliers can mask one another.
5. Repeat Link CAD in a scratch Revit project with identical positioning and explicit confirmed units. Compare visibility, warning, two control points, known distance and elevation. If only placement changes the outcome, address coordination settings first. Record host bytes and total dependency bytes separately before and after reopening. No native tests, savings or link success claimed here.

## Options and recommended interaction

| Approach | Fit |
|---|---|
| Native AutoCAD commands and reference palette | Immediate diagnostic control for the above experiment. Manual tracing is slow for repeated inserts. |
| AutoLISP with DCL on Windows | Best initial fit for APPLOAD and a small review list. Prove bounds, nested transforms and state restoration on the installed edition before relying on them. |
| AutoCAD .NET | Prefer if the trial cannot resolve instance paths, transaction rollback or responsive highlighting reliably. Requires version-specific packaging and deployment. |
| Standalone DWG reader or DXF export | Useful for independent inventory. Partial class support here and conversion differences make unattended rewriting unsafe. |
| Selected-content WBLOCK to a new file | Later alternative when the owner can define the retained area. Test base point, clipped contents, dependencies and metadata. A selected insert may retain unwanted children. |

**Daily flow** — Run one scan in a disposable working copy. Show Model first, a coverage banner and grouped results for external references, unusual bounds, hidden content and unreadable items. Let the user pick the intended area or known grid. Rank by distance outside it, edge contribution and elevation in confirmed units. Without a reference area show measurements only. Keep distance from zero separate from distance to the intended area.

Each row shows type, layer, owner path, occurrence count, handle, reason, bounds and confidence. Zoom and highlight the occurrence. Offer temporary reveal only where the original state can be restored. For clipped or inaccessible children locate the parent and list the reason, source and next inspection step. Never silently unlock, bind or edit a source. Restore view, UCS, layers and isolation on close, cancel and error. If restoration is uncertain, keep the row list-only.

**Later selective removal** — Start with nothing selected. Preview the exact top-level objects, affected occurrences and expected bounds change. Allow only explicitly confirmed independent host objects in a new copy. Keep shared children, proxies, locked items and references report-only. No automatic flatten, explode, origin shift, blanket purge, duplicate removal or source save. Measure a separate unused-data purge trial only after visual and coordinate checks. A smaller file with missing grids fails.

## Proposed next scope and PO decisions

1. Approve a Windows AutoCAD read-only locator trial with a compact DCL list, subject to installed version and edition confirmation. Defer all writing and cleanup.
2. Confirm a picked work boundary plus two control points for ranking and verification. Preserve existing survey coordinates by default.
3. Confirm whether the eventual deliverable should keep live references or be a self-contained selected-content copy. Recommend retaining live references until both sources and alignment are verified.

Trial acceptance should cover the supplied host with and without dependencies plus synthetic off/frozen layers, hidden entities, mirrored and rotated nested blocks, a shared definition, clipped reference, remote Z, valid survey offset and an unsupported object. Require correct occurrence or explicit unresolved status, no paper-space false positives in Model, no unintended changes on cancel/error and matching control points after reload. Confirm the observed Revit symptom independently. Product Owner agreement and approval are required before implementation.
