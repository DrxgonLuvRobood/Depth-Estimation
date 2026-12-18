
# Chapter 6 Homework: การประเมินความลึกของภาพ (Depth Estimation)

ชื่อ-นามสกุล: นาย พงศกร เพชรชูช่วย
รหัสนักศึกษา: 6714951019

## โมเดล AI ที่ใช้
Depth Anything V2 (Small) จาก Hugging Face
ลิงก์: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf

## รายละเอียดการทำงานของแอปพลิเคชัน
แอปนี้ประเมินความลึกของภาพจากรูปภาพเดียว โดยไม่ต้องใช้กล้องพิเศษ

1. รับ path ของรูปภาพจาก command line (ถ้าไม่ระบุ จะใช้ `sample.jpg`)
2. โหลดโมเดลผ่าน `pipeline("depth-estimation")` ของไลบรารี transformers
3. โมเดลประเมินความลึกของแต่ละพิกเซล ได้เป็นภาพขาวดำ ส่วนที่สว่างคือส่วนที่อยู่ใกล้ ส่วนที่มืดคือส่วนที่อยู่ไกล
4. นำภาพต้นฉบับกับภาพความลึกมาวางเทียบกัน แล้วบันทึกเป็น `result.jpg`

## วิธีติดตั้งและรันโปรแกรม (Setup Instructions)
แนะนำให้ใช้ Python 3.12 (3.10-3.12 ใช้ได้)

Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py sample.jpg
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py sample.jpg
```

ครั้งแรกที่รัน โปรแกรมจะดาวน์โหลดไฟล์โมเดลประมาณ 100 MB จึงต้องใช้อินเทอร์เน็ต ผลลัพธ์จะถูกบันทึกเป็น `result.jpg`

## ผลการทำงาน (Screenshots)

ภาพผลลัพธ์ (ซ้าย: ภาพต้นฉบับ, ขวา: ภาพความลึก)

![Result](./images/result.jpg)

หน้าจอขณะรันโปรแกรม

![Terminal](./images/terminal.png)