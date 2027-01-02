# คู่มือ CAD Toolkit

[เริ่มใช้และเลือกคำสั่ง](../README.md)

| งาน | คู่มือ |
|---|---|
| แก้ฟอนต์ทั้ง Style | [FONTFIX](FONTFIX.md) |
| ปักจุดและสร้างตาราง | [GET_NE และ TABLE_NE](SURVEY.md) |
| ค้นหา แสดง และลบตำแหน่งที่เลือก | [CADCLEAN](CADCLEAN.md) |
| ซ่อมขอบเขตและเปลี่ยนไฟล์อ้างอิง | [CADREPAIR และ CADRELINK](REPAIR.md) |

## สถานะและการตรวจสอบ

- [หน่วยและเกณฑ์คำนวณของ CADREPAIR / CADRELINK](UNITS.md)

- [ผลรับงานและข้อจำกัดปัจจุบัน](STATUS.md) ใช้หน้านี้เมื่อสถานะในรายงานเก่าแตกต่างกัน
- [Engineering Contract และ Work Compact](ENGINEERING.md) ยังเป็นข้อเสนอ
- [วิธีตรวจและหลักฐาน](../tests/README.md) · [รายการทดสอบ MS-1 ใน AutoCAD](NATIVE.md)

## ประวัติเรียงตามการพัฒนา

1. [การศึกษา DWG](investigations/CAD-CLEAN-INVESTIGATION.md) ข้อเสนออ่านอย่างเดียวในระยะแรกถูกแทนที่ด้วยการเลือกและยืนยันการลบในสำเนา ไม่ต้องกำหนดขอบเขตงานหรือจุดควบคุม
2. MS-1 · [ฉบับแรก](CAD-Toolkit-MS1-Report.md) → [แก้ไข CADCLEAN](CAD-Toolkit-MS1-Correction-Report.md)
3. MS-2 · [ฉบับแรก](CAD-Toolkit-MS2-Repair-Report.md) → [แก้ไข CADREPAIR และ CADRELINK](CAD-Toolkit-MS2-Correction-Report.md)

ชื่อ `archieve/` ในรายงาน MS-1 และการศึกษาเดิมหมายถึง [archive/](../archive/README.md) ในโครงสร้างปัจจุบัน เก็บรายงานตามวันที่ส่งไว้เพื่อให้ตรวจย้อนกลับได้ ปรับสารบัญ คู่มือ และสถานะพร้อมกันเมื่อมีการเปลี่ยนพฤติกรรม
