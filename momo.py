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
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

def search_momo(keyword, max_pages=3):

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    wait = WebDriverWait(driver, 10)

    results = []

    for page in range(1, max_pages + 1):

        print(f"MOMO 第 {page} 頁")

        url = f"https://www.momoshop.com.tw/search/searchShop.jsp?keyword={keyword}&searchType=1&curPage={page}"

        driver.get(url)

        try:
            wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "li.listAreaLi")
                )
            )
        except:
            print("頁面載入失敗")
            break

        items = driver.find_elements(By.CSS_SELECTOR, "li.listAreaLi")

        for item in items:
            try:
                title_element = item.find_element(By.CSS_SELECTOR, "div.prdNameTitle")
                title_text = title_element.text

                price_element = item.find_element(By.CSS_SELECTOR, "div.money span.price b")
                price_text = price_element.text

                try:
                    link = item.find_element(
                        By.CSS_SELECTOR,
                        "div.prdNameTitle a"
                    ).get_attribute("href")
                except:
                    link = "#"

                if link.startswith("/"):
                    link = "https://www.momoshop.com.tw" + link

                results.append({
                    "platform": "MOMO",
                    "name": title_text,
                    "price": "$" + price_text,
                    "link": link
                })

            except Exception as e:
                print(f"商品資料讀取失敗: {e}")
                continue

        time.sleep(1)

    driver.quit()
    return results