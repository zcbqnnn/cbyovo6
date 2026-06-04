# %%
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

options = Options()
options.add_argument("--no-sandbox")
options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")
options.add_argument("--disable-dev-shm-usage")

def search_PChome(keyword, max_pages=3):
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    wait = WebDriverWait(driver, 10)

    url=f'https://24h.pchome.com.tw/search/?q={keyword}'
    driver.get(url)
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "c-prodInfoV2.c-prodInfoV2--gridCard")))
    time.sleep(2)

    results = []

    for page in range(1, max_pages+1):
        print(f'第 {page} 頁, ', end="")

        items = driver.find_elements(By.CLASS_NAME, "c-prodInfoV2.c-prodInfoV2--gridCard") 
        for item in items:
            try:
                title_text = item.find_element(By.CSS_SELECTOR, ".c-prodInfoV2__title").text
                price_text = item.find_element(By.CSS_SELECTOR, ".c-prodInfoV2__priceValue").text
                link = item.find_element(By.CSS_SELECTOR, ".c-prodInfoV2__link").get_attribute("href")
                
                results.append({
                    "platform": "PChome",
                    "name": title_text,
                    "price": price_text,
                    "link": link
                })
            except Exception as e:
                print(f'商品資料讀取失敗: {e}')
                continue
        print(f'目前累積共 {len(results)} 筆')

        if page == max_pages:
            break

        try:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)
            
            next_btn = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".c-pagination__button.is-next button"))
            )
            
            driver.execute_script("arguments[0].click();", next_btn)
            print("→ 成功點擊下一頁，等待新頁面載入...")
            
            wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".c-prodInfoV2__body"))
            )
            time.sleep(2)
        except Exception as e:
            print(f"\n[錯誤偵錯]: {e}")
            print("已到最後一頁")
            break

    driver.quit()
    return results

# %%