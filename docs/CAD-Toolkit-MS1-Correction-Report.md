# CAD Toolkit MS-1 | Focused correction

1 January 2027 · Complete replacement submission · Engineering verification PARTIAL · PENDING NATIVE ACCEPTANCE

## Coordinator handoff

The corrected entry point is CADCLEAN.lsp, command CADCLEAN. The single file generates its own DCL. Extract separately and compare the manifest before replacing local files. Do not delete the local repository or synchronize by mirroring folders. No Git operation is proposed for Work. The Coordinator owns integration under explicit PO approval.

GitHub main verified twice at 04e89a91e1a997ca85593be1428ad7b4c795cd2c. Remote main has no MS-1 runtime. The implementation baseline is the separately retrieved submission, SHA256 c499a8dec4fce7078dc33eced63dcab576eb73a8cbfa6eb789b1e2f7bfa7ef88. The previous runtime digest begins fc5c8772. The replacement runtime SHA256 is 942ccdca82e60df11a3699e21fb488fa11b093a1defb28542d98f174a8bd5883.

Reviewed the matching report, investigation, proposed contract and workflow, fixture, tests, Windows transcript, two screenshots, supplied command excerpts and the reference host. No prior investigation repeated. The contract, historical records and fixture are preserved. No changes to FONTFIX, GET_NE, TABLE_NE, LayoutPDF.lsp or archived tools. All submission paths and old/new digests are listed in INTEGRATION-MANIFEST.md. No private data or original drawing is required in Git.

## Findings and corrections

### I-01 · Disabled removal — confirmed policy defect

The screenshot and host data identify a direct model INSERT. The former scan added an Xref status to its warning string and guarded its root. The erase gate required a blank string and rejected guarded roots. Thus a normal resolved placement could never pass. The reported placement has no metadata warning in the screenshot. It now qualifies under the modeled conditions. There is no hardcoded handle, filename or layer exemption.

The new gate permits erasing one eligible direct Xref INSERT in the verified working copy. It checks direct root, ownership, layer, visibility, bounds, flags, type, placement identity and reference state again after confirmation. One entdel acts on the selected host entity only. No external drawing write, detach, bind, purge, definition edit or unload is issued. The definition may remain unreferenced. Removing one placement does not guarantee a smaller file. Detach is a separate native operation affecting the full reference and associated definitions. Unload temporarily affects display. Nested references are managed in their owning drawing. See [Autodesk reference management](https://help.autodesk.com/cloudhelp/2027/ENG/AutoCAD-Core/files/GUID-A987D2FF-45BD-474E-99C1-E6316A42F667.htm).

For nested geometry, Show owner clears the filter and selects the exact top-level placement by entity identity. It does not erase anything. Inspect the owner before confirming. Erasing it removes the entire placed subtree here, including hidden contents. A descendant warning alone no longer vetoes that action. Other placements and the shared definition are retained. Editing one leaf independently would require isolating the definition first. The tool never silently edits all instances. Shared children, locked or hidden targets, missing bounds, flagged metadata, dynamic or array placements, uncertain ownership and incomplete scans remain restricted. The impact line explains the applicable action or alternative.

### I-02 and I-03 · Filter and return lifecycle

A concrete invalid access was isolated. Original cc:fill reset the index to zero for an empty view and still invoked cc:select. That function used nth on the empty view and then attempted bounds and insertion access on an absent row. The same state occurs when the final matching object is erased and the dialog reopens with its search retained. The earlier Python adapter quietly returned None for invalid indices and never exercised this dialog path.

A strict adapter rejected the old code at index zero with no list in both zero-hit Hidden & locked and post-erase search refresh. The reference decode yielded zero hits for that filter. This is a reproducible defect and plausible explanation for the reported consp nil. No native stack trace identifies the failing expression. Other triggers remain possible, particularly a failure with a populated list. The native error is not declared resolved.

Selection now clears stale state, checks list and index before access, displays a no-match message and disables row actions until a valid row exists. Removal invalidates the previous view before erasing and rescans even if erase confirmation by readback fails. Restoration and scanning avoid reversing empty lists. Filter changes stay inside DCL. Locate and Reveal deliberately close the modal dialog, wait for Enter, restore visibility and reopen the same filter. Confirmation uses the existing native Yes/No keyword input with No as default. Only canonical Yes passes. No evidence proves typing versus clicking caused the error. Unexpected errors now include the processing stage. A failed visibility restore inhibits final save.

## Verification record

| Check | Result and scope |
|---|---|
| Earlier Windows overlay | Prior PASS per supplied transcript and PO. 13 entries including metadata, 12 manifest paths, runtime hash and four test groups. No claim about corrected Windows execution. |
| Earlier AutoCAD 2026 | Launch and Locate demonstrated. Fixture screenshot shows 19 occurrences. One successful removal reduced spans from 10001 / 8001 / 500 to 204 / 18 / 0 at INSUNITS 4. Bytes increased from 41,563 to 41,776. Intermittent errors and inability to erase the selected Xref were prior FAIL observations. |
| Old versus corrected filter paths | PASS in strict adapter. Old invalid reads reproduced twice. Corrected empty model, six empty searches, zero hidden results, invalid index, clearing search and post-delete refresh handled. |
| Preview and save | PASS in simulation. Dialog, Locate, return, Reveal, return and exit sequence traced. Visibility rollback, failed restore interlock, original-path rejection, post-erase rescan and copy-only save checked. |
| Fixture | PASS in simulation. Geometry and layer cases reconstructed from NativeFixture.lsp. 19 to 18 rows, expected span change and four hidden or locked hits. Native fixture files were unavailable. No new DWG generated here. |
| Placements | PASS in simulation. Two Xref instances, confirmation decline, invalid token, lock, stale layer, missing bounds, metadata and sibling preservation. Second nested owner selected and erased with first owner and shared child retained. |
| Real host | PARTIAL. Supplied file matched the prior decode input byte for byte. Replayed 302 direct and 399 nested occurrences including two Xrefs. Decoder warning 4 remains. Neither source DWG available. Both candidates also exercised with artificial bounds and resolution flags to test the gate only. |
| Native correction | BLOCKED here. No AutoCAD or Revit runtime. Mouse and keyboard input equivalence, real erase, restoration, drawing size, source hashes after native use, link behavior and repeatability remain open. No corrected native PASS. |

Run python -m pip install sexpdata==1.0.2 then python tests/check.py from the extracted package. Linux adapter checks execute selected Lisp forms with mock database, dialog and input functions. They do not emulate the AutoCAD runtime. For the optional private comparison append the decoded JSON path and previous CADCLEAN.lsp path in that order. Use the historical report's private decode procedure. See tests/results.txt. No private files are shipped.

## Short PO retest

1. APPLOAD the replacement in AutoCAD 2026. Verify the MS-1 Correction title and use fresh sibling names. In QA switch Hidden & locked, Locate and Reveal, press Enter each time, then search for a nonexistent name and clear it. Verify the window remains usable and layers restore.
2. Inspect a nested line through Show owner. Confirm the correct entire block is selected and decline. Filter to QA_FAR alone, remove it, clear search and save. Repeat the erase on another fresh copy using the other Yes input method. Compare the previous successful spans and check the original.
3. In the real host locate the flagged Xref again. Check identity, then remove that one placement from the copy and reopen. Confirm the other grid, source files, units and intended coordinates remain unchanged. Do not detach merely because a definition remains listed.

See docs/NATIVE.md for exact observations. Capture the F2 stage and action on recurrence. No outstanding design decision blocks this retest. Full-reference detach and shared-definition editing are intentionally outside the one-placement action. No milestone closure or integration authorization inferred.
