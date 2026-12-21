# Django Polls • Tutorial 1–3

โฟลเดอร์นี้รันแยกจากงาน Part 1 ของกลุ่ม ใช้ Python 3.14 และ Django 6.1.4 สำหรับทดลองในเครื่อง
ประวัติช่วง Part 1–2 จัดแบ่งย้อนหลังจากโปรเจกต์ฝึกเดิม ส่วน Part 3 เพิ่มหน้าเว็บและลิงก์ทีละขั้น

## เริ่มใช้งานบน Ubuntu

เปิด Terminal ในโฟลเดอร์ที่มี manage.py ของ Part 3 แล้วรัน

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py test
```

สำหรับฐานข้อมูลใหม่เท่านั้น ใช้คำสั่งนี้เพื่อเพิ่มคำถามและสามตัวเลือก ตัวอย่างใช้รหัสคงที่ การโหลดซ้ำอาจทับข้อมูลรหัสเดียวกัน

```bash
python manage.py loaddata sample_polls
```

หากต้องการเข้า Admin ให้สร้างบัญชีส่วนตัวด้วย `python manage.py createsuperuser` แล้วเปิดเซิร์ฟเวอร์

```bash
python manage.py runserver 8001
```

- [คำถามล่าสุด](http://127.0.0.1:8001/polls/) แสดงไม่เกิน 5 ข้อ
- [รายละเอียด](http://127.0.0.1:8001/polls/1/) แสดงตัวเลือกของคำถาม หากไม่พบคำถามจะตอบ 404
- [จัดการคำถาม](http://127.0.0.1:8001/admin/) สำหรับผู้ดูแล
- เส้นทาง results และ vote แสดงข้อความตัวอย่างตามขอบเขต Part 3 ยังไม่มีการบันทึกคะแนน

ครั้งถัดไปเปิดใช้งาน venv แล้วรัน runserver ได้เลย กด Ctrl+C เพื่อหยุด
