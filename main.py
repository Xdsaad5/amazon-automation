import time
import schedule
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def run_amazon_task():
    print("Starting Amazon automation...")


    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.set_page_load_timeout(30)  # prevent infinite waiting

    try:
        driver.get("https://www.amazon.com")
        wait = WebDriverWait(driver, 20)

        print("Page Title:", driver.title)


        search_box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
        print("Search box found ")
        search_box.send_keys("laptop")
        search_box.send_keys(Keys.RETURN)


        time.sleep(3)
        driver.execute_script("window.scrollBy(0, 800);")
        time.sleep(2)


        product_images = wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "img.s-image"))
        )
        print(f"Found {len(product_images)} product images")


        if product_images:
            first_product = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "img.s-image"))
            )
            print("Clicking on first product...")
            driver.execute_script("arguments[0].click();", first_product)
            time.sleep(5)
            print(" Product page loaded successfully")
        else:
            print(" No product images found.")

        time.sleep(3)

    except Exception as e:
        print (" Error during automation:", e)

    finally:
        driver.quit()
        print("Automation finished, browser closed.")



print("Scheduler started... running first task immediately")
run_amazon_task()
schedule.every().day.at("12:00").do(run_amazon_task)

while True:
    schedule.run_pending()
    time.sleep(1)