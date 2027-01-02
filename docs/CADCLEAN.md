# CADCLEAN | Windows AutoCAD

Use full Windows AutoCAD with Visual LISP and ActiveX. No Python, external DCL or installation package is needed for daily use. Mac, Web, LT and other CAD hosts have not been qualified.

## เริ่มใช้งาน

1. แตก ZIP แล้วใช้ APPLOAD โหลด CADCLEAN.lsp จากตำแหน่งที่เชื่อถือได้ เปิดแบบที่มีชื่อไฟล์แล้วในแท็บ Model ใช้มุมมอง Top และบันทึกงานค้างเองก่อนเริ่ม
2. พิมพ์ CADCLEAN เลือกชื่อ DWG ใหม่ในโฟลเดอร์เดิม โปรแกรมจะ Save As ก่อนสแกน ตรวจชื่อไฟล์ที่เปิดอยู่เสมอ
3. เลือก Outliers & edges หรือ Hidden & locked หรือค้นหาชื่อ Layer, Block, เหตุผล หรือ Handle แล้วกด Find เลือกแถวแล้วกด Locate หรือ Reveal กด Enter เพื่อกลับ
4. ตรวจตำแหน่งจริงก่อนลบ กด Remove one แล้วตอบ Yes เฉพาะเมื่อแน่ใจ หากเลือก INSERT ระดับบนจะลบทั้งก้อนเฉพาะตำแหน่งนั้น กด Enter ที่คำถามเพื่อตอบ No
5. กด Save copy แล้วดูผลที่บรรทัดคำสั่งด้วย F2 หากต้องการทิ้งการแก้ไขให้กด Exit unsaved แล้วปิดสำเนาโดยไม่บันทึก การออกจากหน้าต่างไม่ได้ย้อนการแก้ไขในหน่วยความจำ

## Reading the results

The list starts with all model occurrences. Search matches any part of the path, layer or reason. Clear the query and press Find to reset. Path is a display field only. Editing its text does not retarget the selected row. Use F2 after Locate for long paths. Zoom uses a WCS square and marks approximate bounds in yellow. Highlight applies to the top-level owner. A zero-size point or unavailable reference may have only a center or insertion point.

- OUTLIER? is a relative size or distance signal. EDGE marks a contributor to the measured envelope. Neither implies an error. A survey grid or legitimate site can be distant.
- OFF, FROZEN and INVISIBLE indicate layer or entity properties, including inherited warnings. LOCKED describes edit protection. Reveal temporarily thaws and turns on local path layers. It can expose other objects on those layers. It attempts object visibility only on eligible direct primitives. Enter restores changed properties and attempts the previous view. Never save after a restore warning.
- BLOCK and NESTED show placement paths. Repeated definitions appear under each parent. XREF labels are hints from block flags. Verify actual status in the XREF palette. Resolve missing dependencies separately before judging the link.
- INSPECT, METADATA/FLAGS, CHECK-CONTENTS, DYNAMIC, ARRAY, missing bounds, dependency and read errors limit editing. Gray Remove means inspect only. A block may contain protected descendants. No unlock, detach, bind, explode, shared definition edit or automatic purge is performed.

## Final check

The output name must be new. An existing name is rejected even after a file picker overwrite prompt. Work locally with exclusive access, away from simultaneous saves or sync conflicts. Save As switches the active document and may change DWG format according to AutoCAD settings. Use a compatible host. The original is never the final save target.

Compare visible geometry, layers, units, grids, elevations and references after reopening the saved copy. The console compares initial copy and final file bytes, plus readable top-level model spans in drawing units. Saving can increase file size. Do not judge link quality from size alone. If uncertain close without saving and start again from the original. The initial Save As file remains on disk.

## MS-1 Correction

เมื่อกรองแล้วไม่มีรายการ ให้ล้าง Search กด Find และเลือก All occurrences หน้าต่างจะซ่อนชั่วคราวตอน Locate, Reveal หรือรอคำตอบการลบ กด Enter หลังดูวัตถุเพื่อกลับหน้าต่างเดิม

- Xref ระดับ Model ที่ผ่านเงื่อนไขใช้ Remove one ได้ ลบเฉพาะตำแหน่งที่เลือกในสำเนา ไฟล์อ้างอิงและตำแหน่งอื่นยังอยู่ ถ้ายังเห็นชื่อใน XREF ให้ตรวจสถานะก่อน อย่า Detach เพียงเพราะชื่อยังอยู่
- เมื่อเลือกวัตถุซ้อน กด Show owner เพื่อกลับไปเลือก Block ชั้นบน ระบบจะล้างตัวกรอง ตรวจด้วย Locate อีกครั้งก่อนลบ การลบจะทำให้ทั้งก้อนหายจากตำแหน่งนั้น ถ้าต้องการเอาออกเพียงเส้นเดียวให้ตอบ No
- CHECK-CONTENTS warns about the entire placement. Its children may be hidden, protected or referenced. Children cannot be erased from a shared definition here. For one changed instance, create a unique definition and replace only that instance separately in AutoCAD. Editing the original shared definition can change all placements.
- For a locked, hidden or flagged target inspect its properties and dependencies first. Resolve missing references in the XREF palette. If full disconnection is intended, review all placements, layouts and dependent layers in the copy before using native Detach separately. Unload only suppresses a reference until reloaded. Never edit a source DWG as a shortcut.

## ตัวอย่างตัดสินใจก่อนกด Remove one

สมมติว่าประตูสองบานใช้ Block เดียวกัน และรายการที่เลือกเป็นเส้นในบานที่สอง กด **Show owner → Locate** แล้ว Enter กลับมา ตรวจชื่อและตำแหน่งอีกครั้ง ถ้าต้องการลบทั้งบานที่สองจึงกด **Remove one** และยืนยัน หากต้องเก็บบานไว้ให้ตอบ No การแก้เส้นในนิยามร่วมอาจกระทบทั้งสองบาน

กรณี Xref ที่ลบได้ คำสั่งลบตำแหน่งเดียวในสำเนา ใช้ [คู่มือเปลี่ยนไฟล์อ้างอิง](REPAIR.md) หากต้องการเก็บตำแหน่งแต่เปลี่ยนไฟล์ต้นทาง

[คู่มือทั้งหมด](README.md)
