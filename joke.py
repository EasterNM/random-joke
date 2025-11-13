import requests
import time
import sys

def get_random_joke():
    """
    ฟังก์ชันสำหรับดึงมุกตลก (Setup + Punchline) จาก API
    """
    
    # API นี้จะส่งมุกตลกทั่วไป (general) แบบสุ่ม
    url = "https://official-joke-api.appspot.com/random_joke"
    
    # ใส่ User-Agent (เป็น practice ที่ดี)
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        # ตรวจสอบว่า API คืนค่า error หรือไม่
        response.raise_for_status() 
        
        # แปลง JSON
        data = response.json()
        
        # API นี้จะคืนค่า {"type": "...", "setup": "...", "punchline": "...", "id": ...}
        # เราดึงแค่ 2 ส่วนที่ต้องการ
        return data['setup'], data['punchline']
        
    except requests.exceptions.HTTPError as err:
        print(f"Error: API ส่งข้อผิดพลาดกลับมา (Error Code: {err.response.status_code})")
    except requests.exceptions.Timeout:
        print("Error: การเชื่อมต่อหมดเวลา (Timeout)")
    except requests.exceptions.RequestException as e:
        print(f"Error: ไม่สามารถเชื่อมต่อ API ได้ ({e})")
    except (KeyError, ValueError):
        print("Error: ข้อมูลจาก API ไม่ถูกต้อง หรือไม่สมบูรณ์")
        
    return None, None # คืนค่าว่างถ้าล้มเหลว

def display_joke(setup, punchline):
    """
    ฟังก์ชันสำหรับแสดงผลมุกตลก (รอเฉลย)
    """
    print("\n" + "=" * 30)
    print("🎤 กำลังโหลดมุกตลก...")
    
    # 1. แสดงคำเกริ่น (Setup)
    print(f"\n{setup}")
    
    # 2. รอผู้ใช้กด Enter (แทนการใช้ time.sleep)
    try:
        input("\n... (กด Enter เพื่อดูเฉลย)")
    except KeyboardInterrupt: # ถ้าผู้ใช้กด Ctrl+C เพื่อออก
        print("\nขอบคุณครับ!")
        sys.exit() # ออกจากโปรแกรม
    
    # 3. แสดงคำเฉลย (Punchline)
    print(f"\n🤣 ... {punchline} ... 🤣")
    print("=" * 30)

# --- ส่วนหลักของโปรแกรม (Main Program) ---
if __name__ == "__main__":
    print("--- 🃏 Random Joke Generator ---")
    print("กด Ctrl+C เพื่อออกโปรแกรมได้ตลอดเวลา")
    
    try:
        while True:
            # 1. ดึงมุก
            setup, punchline = get_random_joke()
            
            # 2. ถ้าดึงสำเร็จ ก็แสดงผล
            if setup and punchline:
                display_joke(setup, punchline)
            
            # 3. ถามว่าเล่นอีกมั้ย
            another = input("\nเล่นอีกมั้ย? (พิมพ์ y เพื่อเล่นต่อ / หรือปุ่มอื่นเพื่อออก): ").strip().lower()
            
            if another != 'y':
                break # ออกจาก while loop
                
    except KeyboardInterrupt:
        pass # ถ้ากด Ctrl+C ตอนถาม "เล่นอีกมั้ย" ก็ให้ออกเงียบๆ
        
    print("\nขอบคุณที่ใช้บริการ! 👋")
    