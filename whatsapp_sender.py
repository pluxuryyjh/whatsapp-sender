from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

# ================== Налаштування ==================
contact_name = input("Введіть ім'я контакту (в точності як в месенджері): ")  # Назва чату або контакту
message = input("Введіть текст, який потрібно відправити: ")  # Текст, який потрібно відправляти
interval_seconds = int(input("Введіть інтервал відправки (в секундах): "  # Інтервал відправки в секундах
repeats = int(input("Введіть кількість повторів відправки повідомлення: "))              # Кількість разів
# ===================Далі нічого чіпати не потрібно!!!!!================================

chrome_profile_path = os.path.expanduser("~/.chrome-whatsapp")

print("Відскануйте QR-код один раз при першому запуску.")

options = webdriver.ChromeOptions()
options.add_argument(f"user-data-dir={chrome_profile_path}")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--no-sandbox")

driver = None

def start_whatsapp():
    global driver
    if driver:
        try:
            driver.title  
            return
        except:
            driver.quit()
            driver = None

    driver = webdriver.Chrome(options=options)
    driver.get("https://web.whatsapp.com")
    input("Відскануйте QR-код та натисніть Enter...")
    WebDriverWait(driver, 60).until(
        EC.presence_of_element_located((By.XPATH, '//div[@role="textbox"]'))
    )

try:
    for i in range(repeats):
        start_whatsapp()  

        try:
            chat_xpath = f'//span[@title="{contact_name}"]'
            WebDriverWait(driver, 30).until(
                EC.element_to_be_clickable((By.XPATH, chat_xpath))
            ).click()
        except:
            print(f"Не вдалося знайти чат '{contact_name}'. Спробую через 5с...")
            time.sleep(5)
            continue

        try:
            msg_xpath = '//div[@contenteditable="true"][@data-tab="10"]'
            msg_box = WebDriverWait(driver, 20).until(
                EC.element_to_be_clickable((By.XPATH, msg_xpath))
            )
            
            msg_box.click()
            msg_box.clear()
            msg_box.send_keys(message)
            # Відправляємо фізичним Enter
            msg_box.send_keys(Keys.ENTER)
            
            print(f"[{i+1}/{repeats}] Успішно відправлено")
        except Exception as e:
            print(f"Помилка відправки: {str(e)[:100]}...")

        if i < repeats - 1:
            time.sleep(interval_seconds)

finally:
    if driver:
        driver.quit()

print("Готово! Всі повідомлення відправлено.")
