# 🃏 Random Joke Generator

โปรแกรมดึงและแสดงมุกตลกสุ่มจาก API โดยมีการรอเพื่อให้ผู้ใช้ได้คิดเฉลยก่อนเห็นคำตอบ

## ✨ ฟีเจอร์

- 🎤 ดึงมุกตลก (Setup + Punchline) จาก API อย่างสุ่ม
- ⏸️ รอผู้ใช้กด Enter เพื่อดูเฉลย
- 🔄 เล่นได้หลายครั้งต่อเนื่องกัน
- ⚠️ จัดการข้อผิดพลาด (Error Handling) อย่างดี
- 🛑 สามารถออกโปรแกรมด้วย Ctrl+C ได้ตลอดเวลา

## 📋 ความต้องการ (Requirements)

- Python 3.6 ขึ้นไป
- Library `requests`

## 🚀 วิธีติดตั้งและรัน

### 1. ติดตั้ง Dependency
```bash
pip install requests
```

### 2. รันโปรแกรม
```bash
python joke.py
```

## 📖 วิธีใช้งาน

1. รันโปรแกรม
2. อ่านคำเกริ่น (Setup) ของมุกตลก
3. กด **Enter** เพื่อดูคำเฉลย (Punchline)
4. เลือกว่าจะเล่นต่อหรือไม่โดยพิมพ์ `y` เพื่อเล่นอีกครั้ง หรือตัวอักษรอื่นเพื่อออก
5. กด **Ctrl+C** ได้ตลอดเวลาเพื่อออกจากโปรแกรม

### ตัวอย่างการรัน
```
--- 🃏 Random Joke Generator ---
กด Ctrl+C เพื่อออกโปรแกรมได้ตลอดเวลา

==============================
🎤 กำลังโหลดมุกตลก...

Why don't scientists trust atoms?

... (กด Enter เพื่อดูเฉลย)
🤣 ... Because they make up everything! ... 🤣
==============================

เล่นอีกมั้ย? (พิมพ์ y เพื่อเล่นต่อ / หรือปุ่มอื่นเพื่อออก):
```

## 🔧 โครงสร้างโค้ด

### ฟังก์ชัน `get_random_joke()`
- ดึงมุกตลกจาก [Official Joke API](https://official-joke-api.appspot.com/)
- คืนค่า tuple ของ `(setup, punchline)`
- จัดการ Error ต่างๆ เช่น:
  - HTTP Error (ข้อผิดพลาดจาก API)
  - Timeout (การเชื่อมต่อหมดเวลา)
  - Connection Error (ไม่สามารถเชื่อมต่อ)
  - JSON parsing error (ข้อมูลไม่ถูกต้อง)

### ฟังก์ชัน `display_joke(setup, punchline)`
- แสดงคำเกริ่น (Setup)
- รอผู้ใช้กด Enter
- แสดงคำเฉลย (Punchline)
- รองรับการยกเลิกด้วย Ctrl+C

### ส่วนหลัก (Main Program)
- Loop หลักที่ดึงมุกและแสดงผลซ้ำๆ
- ถามผู้ใช้ว่าเล่นต่อหรือออก

## 🌐 API ที่ใช้

**Official Joke API**
- Endpoint: `https://official-joke-api.appspot.com/random_joke`
- Method: GET
- Response Format:
```json
{
  "type": "general",
  "setup": "Why don't scientists trust atoms?",
  "punchline": "Because they make up everything!",
  "id": 1
}
```

## ⚙️ การตั้งค่า

### Timeout
ตั้งค่าเวลา timeout ไว้ที่ 10 วินาที (สามารถแก้ไขได้ใน `get_random_joke()`)

### User-Agent
ใช้ User-Agent ของ Chrome เพื่อให้ API ไม่ปฏิเสธการขอ

## 🐛 การจัดการข้อผิดพลาด

โปรแกรมจัดการข้อผิดพลาดต่อไปนี้อย่างเป็นระบบ:

| ข้อผิดพลาด | การจัดการ |
|----------|---------|
| HTTP Error | แสดง Error Code |
| Timeout | แจ้งว่าหมดเวลา |
| Connection Error | แสดงข้อความข้อผิดพลาด |
| Invalid Data | แจ้งว่าข้อมูลไม่ถูกต้อง |
| Ctrl+C | ออกเงียบๆ |

## 📝 หมายเหตุ

- โปรแกรมใช้ภาษาไทยในหมายเหตุและข้อความตรวจสอบ
- API นี้ให้บริการมุกตลกประเภท "general" (ปลอดภัย)
- อาจจำเป็นต้องมี Internet connection เพื่อรันโปรแกรม

## 📄 License

Free to use for educational purposes

## 👨‍💻 Author

Created for learning Python and API usage

---

ขอบคุณที่ใช้บริการ! 👋
