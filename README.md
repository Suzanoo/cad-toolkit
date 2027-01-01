# 🧰 CAD Toolkit

A lightweight collection of practical AutoCAD tools for everyday engineering and CAD workflows.

The project focuses on small tools that solve real drafting problems with minimal setup:

> **Load → Run command → Get the job done**

Most tools are currently written in AutoLISP and can be loaded directly with AutoCAD `APPLOAD`.

---

## ✨ Tools

### 🔤 Font Doctor

**File:** `FONT_DOCTOR.lsp`  
**Command:** `FONTFIX`

Finds suspicious AutoCAD text styles and helps replace missing or problematic fonts.

Features:

- 🔎 Scans drawing text styles
- ⚠️ Detects missing or suspicious fonts
- 📊 Shows affected object counts
- 💡 Suggests replacement fonts
- 🔄 Provides alternative font choices
- 📂 Allows manual font selection
- 🛡️ Keeps the original style when no change is required

### 📍 Get N/E Coordinates

**File:** `GET_NE.lsp`  
**Command:** `GET_NE`

Pick points directly in AutoCAD and record their survey coordinates.

Coordinate convention:

- **X = Easting (E)**
- **Y = Northing (N)**

The tool creates persistent `NE_POINT_MARKER` objects containing:

- Point number
- Northing
- Easting

Coordinate data is stored as AutoCAD XData using:

```text
SURVEY_NE_DATA

## DWG Cleanup and Revit Preparation

- **CADCLEAN** - Inspect, reveal, locate and selectively remove unwanted drawing objects.
- **CADREPAIR** - Targeted extents repair and geometry correction on a separate DWG copy.
- **CADRELINK** - Optional Xref replacement helper; native XREF management is preferred.

Load the relevant LSP using APPLOAD and run its command.

Documentation:

- [CADCLEAN Guide](docs/CADCLEAN.md)
- [CADREPAIR Guide](docs/REPAIR.md)
- [Geometry Coverage and Revit Preparation](docs/CAD-Toolkit-MS2-Correction-Report.md)
- [Acceptance Status](docs/STATUS.md)
- [Documentation Index](docs/README.md)

MS-1 and MS-2 have passed PO native usage acceptance within the documented boundaries.
