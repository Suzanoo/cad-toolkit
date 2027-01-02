# Verification guide

Use a disposable environment at repository root. The adapters parse selected production Lisp forms with substitute objects. They cannot validate DCL rendering, COM, native saves or Revit.

```sh
python -m pip install sexpdata==1.0.2
python tests/check.py
python tests/repair.py
```

| Coverage | Preserved evidence |
|---|---|
| [check.py](check.py) · MS-1 scan, dialog state, owner, copy and restoration | [MS-1 results](results.txt) |
| [repair.py](repair.py) · MS-2 corrected selection, geometry, erase and repath | [original candidate](repair-original-results.txt) and [correction](repair-results.txt) |

Historical results include private replay sections. A normal run only exercises the built-in cases. Report results separately from [PO acceptance](../docs/STATUS.md).

## Native fixture

In a disposable blank unnamed metric drawing, APPLOAD [NativeFixture.lsp](NativeFixture.lsp), run CCFIXTURE and save as QA.dwg. Follow the [MS-1 checklist](../docs/NATIVE.md) for the 19-occurrence baseline. Keep this fixture separate from production drawings.

## Optional private replay

Work entirely outside the repository. Copy [decode.mjs](decode.mjs) to a private scratch root and place a copy of the toolkit under package/ there. From that scratch root use Node with `npm install --ignore-scripts @mlightcad/libredwg-web@0.10.5`, then `node decode.mjs "input.dwg"` on an authorized local copy. The decoder creates private-db.json exclusively. Run `python package/tests/check.py private-db.json`. Incomplete decoding and absent external references limit coverage.

The repair adapter accepts its own prepared input via `python package/tests/repair.py private-replay.json`. The decoder output is not that input. Keep drawings, decoded geometry, screenshots, logs and paths out of Git and submissions. Ignore patterns are a backstop only.

## MS-2A

The normal repair.py run includes 24 physical representations, rejection and copy guards, scaled block exclusions, and mocked mixed-unit Xref reload. Keep Python assertions enabled. For the optional authorized metre fixture only, run `python package/tests/reference_units.py private-db.json` from private scratch after decoding as above. It checks header and numeric ARC gates only. Native box availability, object eligibility, reload and file preservation require the host. See [calculation rules](../docs/UNITS.md).
