# Django polls · Nititorn

แยกโปรเจกต์ฝึกเดิมออกเป็น 3 ช่วงตามบทเรียน แต่ละโฟลเดอร์รันได้เองและมีฐานข้อมูลแยกกัน

| โฟลเดอร์ | ลองเปิดหลังรันเซิร์ฟเวอร์ |
| --- | --- |
| djangotutorial-part1 | /polls/ แสดงข้อความทักทาย |
| djangotutorial-part2 | /admin/ เพิ่มคำถาม หลังสร้างบัญชีด้วย python manage.py createsuperuser |
| djangotutorial-part3 | /polls/ ดูคำถามล่าสุดและกดดูตัวเลือก |

เปิด Terminal ในโฟลเดอร์ของ Part ที่ต้องการ หลังเปิด venv แล้วรัน

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py runserver 8001
```

เปิด http://127.0.0.1:8001/polls/ หรือ http://127.0.0.1:8001/admin/
ใช้ Ctrl+C หยุดก่อนเปลี่ยน Part
สำหรับ Part 3 บนฐานข้อมูลใหม่ รัน `python manage.py loaddata sample_polls` ก่อนเริ่มเซิร์ฟเวอร์เพื่อโหลดคำถามตัวอย่าง
