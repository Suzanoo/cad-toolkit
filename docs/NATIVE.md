# MS-1 correction | AutoCAD 2026 focused retest

Use disposable local copies. APPLOAD the replacement CADCLEAN.lsp in the active drawing. Confirm the MS-1 Correction title. Use a fresh sibling output name for each run. Existing QA.dwg is suitable. If unavailable, load tests/NativeFixture.lsp in a blank unnamed metric Model drawing, run CCFIXTURE and save as QA.dwg.

1. In QA, expect 19 occurrences. Choose Hidden & locked. Locate and Reveal QA_OFF, press Enter after each and verify the same view of the list returns. Check the off state is restored. Search an impossible name, then clear Search and press Find. Empty results must keep the dialog open with row actions disabled. Repeat switching filters several times.
2. Find QA_IN under Blocks & nested. Choose the second nested LINE, click Show owner and Locate. Confirm it selects the second entire QA_OUT placement near X 200. Decline removal. Verify both placements remain.
3. Switch to All occurrences. Find QA_FAR alone. Decline once by pressing Enter. Then confirm Yes. The list should be empty until Search is cleared. Expect 18 occurrences and spans 204 / 18 / 0 after Save copy. Reopen and check original unchanged, INSUNITS unchanged and no other loss. Repeat only this removal on a fresh copy using the other Yes input method (typing versus mouse). Record bytes without imposing a reduction threshold.
4. In the real host, select Hidden & locked even when it has zero hits. Return to Xrefs & gaps, locate the previously identified unwanted placement and check its handle, layer and contents. Confirm Remove one only for that host placement. After saving and reopening verify the other grid placement and source files are untouched. The erased reference may still be listed as unreferenced. Do not detach to satisfy this test.
5. If available, reload the cleaned copy in a disposable Revit model with identical placement and units. Compare intended grids and warnings. This check remains separate.

If CADCLEAN stops, capture the F2 lines including stage, filter, search, action and input method. Close the working copy without saving if visibility or geometry is uncertain. Report each check separately.
