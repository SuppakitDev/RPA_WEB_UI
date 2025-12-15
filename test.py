import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



def main():
    # 🔧 1) บอก Python ว่า localhost ไม่ต้องผ่าน proxy
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"

    # ถ้าเคยตั้ง proxy ใน env ไว้ ก็ลบออกใน script เลย (กันเหนียว)
    for var in ["HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"]:
        os.environ.pop(var, None)

    # 🔧 2) ตั้งค่า Chrome
    options = Options()
    options.add_argument("--start-maximized")
    # ถ้าอยากบังคับไม่ใช้ proxy เลย (ให้ไป direct)
    options.add_argument("--proxy-server=direct://")
    options.add_argument("--proxy-bypass-list=*")

    # 🔧 3) สร้าง driver (ใช้ Selenium Manager หาตัว driver ให้เอง)
    driver = webdriver.Chrome(options=options)

    # 🔧 4) ทดลองเปิดเว็บ
    driver.get("http://10.236.36.155/MedicalGlobal/")
    print("Title =", driver.title)

    
     # ---------------------------
    # 2) ใส่ User / Pass
    # ---------------------------
    username = driver.find_element(By.ID, "empcode")  # 🔥 เปลี่ยน selector ให้ตรงเว็บจริง
    password = driver.find_element(By.ID, "birthday")

    username.send_keys("19125")   # 🔥 ใส่ user จริง
    password.send_keys("55030460")

    # ---------------------------
    # 3) กด ENTER เพื่อ Login
    # ---------------------------
    password.send_keys(Keys.ENTER)

    wait = WebDriverWait(driver, 20)

    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(text(),'ใช่ แสดงข้อมูล')]")
    )).click()


    print("Login script executed!")
    
    time.sleep(20)  # รอให้เห็นหน้าเว็บสักพักก่อนปิด



    driver.quit()

if __name__ == "__main__":
    main()
