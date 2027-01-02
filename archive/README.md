# Historical experiments · ห้ามใช้กับแบบทำงาน

ไฟล์ทั้งสี่ย้ายจาก `archieve/` มาไว้ที่นี่โดยคงเนื้อหาเดิม ห้ามโหลดโฟลเดอร์นี้อัตโนมัติ ใช้ [เครื่องมือปัจจุบัน](../README.md) สำหรับงานจริง

| ไฟล์ | ข้อควรทราบ |
|---|---|
| [cleanup_v.scr](cleanup_v.scr) | ล้างข้อมูลและ QSAVE ลงแบบที่เปิดอยู่ |
| [dwg_audit_report.lsp](dwg_audit_report.lsp) | AUDITREPORT ใช้เกณฑ์ระยะที่ขึ้นกับหน่วยแบบ |
| [revit_clean.lsp](revit_clean.lsp) | REVITCLEAN ลบวัตถุตามประเภทและ QSAVE |
| [run_revit_clean.scr](run_revit_clean.scr) | ตัวเรียกทดลองอ้างตำแหน่งเฉพาะเครื่อง ห้ามใช้เป็นตัวติดตั้ง |

แก้ bookmark เก่าให้ชี้มาที่ archive/ ไม่มี alias สำหรับชื่อเก่า ตรวจสคริปต์ภายนอกที่อ้างชื่อเดิมก่อนใช้งาน ไม่ต้องเปลี่ยน APPLOAD ของเครื่องมือหลัก
