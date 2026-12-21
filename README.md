| djangotutorial-part1 | /polls/ แสดงข้อความทักทาย |
| djangotutorial-part2 | /admin/ เพิ่มคำถาม หลังสร้างบัญชีด้วย python manage.py createsuperuser |
| djangotutorial-part3 | /polls/ ดูคำถามล่าสุดและกดดูตัวเลือก |

เปิดใช้งาน venv
source ~/Desktop/softdev2/.venv/bin/activate

เลือก Part
cd ~/Desktop/softdev2/Django/softdev2-django/djangotutorial-part1
cd ~/Desktop/softdev2/Django/softdev2-django/djangotutorial-part2
cd ~/Desktop/softdev2/Django/softdev2-django/djangotutorial-part3

เปิด Server
python manage.py runserver

ถ้าเปิด Part นั้นครั้งแรก ให้สร้างตารางฐานข้อมูลก่อนด้วย
python manage.py migrate

สำหรับ Part 3 ถ้าฐานข้อมูลยังว่าง ให้โหลดข้อมูลตัวอย่างด้วย
python manage.py loaddata sample_polls
