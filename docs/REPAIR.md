# CADREPAIR | MS-2 Correction | Windows AutoCAD 2026

1. เปิด Xref_L1.dwg ต้นฉบับที่บันทึกแล้วใน Model หน่วย mm โหลด CADREPAIR.lsp ผ่าน APPLOAD แล้วพิมพ์ CADREPAIR ตรวจชื่อหน้าต่าง MS2 Correction
2. ตรวจรายการก่อนกด Repair copy ครั้งเดียว โปรแกรมเลือกไว้ล่วงหน้า ใช้ Ctrl + คลิกเพื่อเก็บสิ่งที่จำเป็น คำว่า satellite หมายถึง HATCH ที่อยู่นอกกลุ่มหลักและมีกล่องขนาดใกล้เคียงกันในเลเยอร์เดียวกัน ไม่ได้หมายความว่าเป็นวัตถุเสียเสมอไป คง AUDIT/PURGE ไว้ที่ปิดตามค่าเริ่มต้น
3. รอข้อความ Saved และดู F2 เปิดสำเนา _REPAIRED.dwg ที่ระบุในข้อความ หากชื่อซ้ำจะมีเลขต่อท้าย ให้ใช้ชื่อที่เพิ่งได้ ตรวจขนาดและปิดสำเนา ใช้ XREF ในสำเนาแบบหลัก เลือก Xref ที่ต้องการ เปลี่ยน Path เป็นไฟล์ใหม่แล้ว Reload และ Save
4. Link CAD แบบหลักที่อัปเดตแล้วใน Revit คงหน่วย mm ตำแหน่งและมุมมองเดิม ตรวจสามบริเวณที่วงไว้ รวมทั้งเส้นกริด แนวอาคาร และระยะที่ทราบค่า

ทางเลือกสำหรับแบบหลักที่มี Xref วางครั้งเดียว เปิดต้นฉบับ Host โหลด LSP ในเอกสารนั้น แล้วใช้ CADRELINK คลิก Xref ใน Model เลือก DWG ใหม่ ตรวจชื่อทั้งคู่แล้วตอบ Yes โปรแกรมสร้าง _REVIT.dwg และชี้ไปยัง Path แบบเต็ม ห้ามย้ายไฟล์โดยไม่ตรวจ Path ไม่ต้องใช้คำสั่งนี้ถ้าใช้ XREF แล้ว

## Native acceptance

One end-to-end run is sufficient. The original source is preferred. From the original, expect up to five hatch removals, three low points and one converted arc if native eligibility agrees. On a previously repaired source, only the five hatches may remain. Selection and native flags take precedence. No mandatory count or target size. The dialog estimates removal only. F2 shows proposals, held items, applied handles, measured spans and remaining candidates. Missing bounds reduce coverage.

Use the resulting copy only after Saved. If stopped, discard that output and close without saving. The initial Save As may leave a sibling file. Never overwrite the authoring set. A pending-edit message requires saving or discarding unsaved changes first. CADRELINK is optional. Use native XREF when references are shared or nested. Preserve the relative folder structure and confirm the resolved path.

Record the final source span, original integrity, reopened copy, host reference transform, intended geometry and Revit result. Pass requires the marked stray groups gone, no new unwanted extent, grid and required details retained, correct coordination and a usable link. Keep any failure stage and F2 text private.
