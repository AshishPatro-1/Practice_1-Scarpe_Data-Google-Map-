from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# HOW MANY REVIEWS PER PLACE
MAX_REVIEWS_PER_PLACE = 5

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")  
browser = webdriver.Chrome(options=options)
wait = WebDriverWait(browser, 20)

urls = [
    "https://www.google.com/maps/place/Papa+John's+Pizza/@40.7936551,-74.0124687,17z/data=!3m1!4b1!4m5!3m4!1s0x89c2580eaa74451b:0x15d743e4f841e5ed!8m2!3d40.7936551!4d-74.0124687",
    "https://www.google.com/maps/place/Lucky+Dhaba/@30.653792,76.8165233,17z/data=!3m1!4b1!4m5!3m4!1s0x390feb3e3de1a031:0x862036ab85567f75!8m2!3d30.653792!4d76.818712",
]

try:
    for i, url in enumerate(urls, start=1):
        browser.get(url)

        
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.F7nice")))

        # TITLE
        full_title = browser.title
        title = full_title.split("·")[0].split("-")[0].strip()

        # RATING
        rating_value = ""
        try:
            rating_el = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "div.F7nice span span[aria-label*='stars']")
                )
            )
            rating_label = (rating_el.get_attribute("aria-label") or "").strip()
            rating_value = rating_label.split(" ")[0] if rating_label else ""
        except Exception:
            rating_value = ""

        # ADDRESS
        address = ""
        try:
            address_el = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "button[data-item-id='address'] div.Io6YTe")
                )
            )
            address = address_el.text.strip()
        except Exception:
            address = ""

        print(f"{i} - {title}")
        print(f"  rating:  {rating_value if rating_value else '(not found)'}")
        print(f"  address: {address if address else '(not found)'}")

        # REVIEWS (texts)
        try:
            reviews_button = wait.until(
                EC.element_to_be_clickable(
                    (
                        By.CSS_SELECTOR,
                        "button[jsaction*='pane.rating.moreReviews'], "
                        "button[aria-label*='reviews'], "
                        "a[aria-label*='reviews']",
                    )
                )
            )
            reviews_button.click()
        except Exception:
            pass

        # wait for main content 
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='main']")))

        review_text_nodes = browser.find_elements(
            By.CSS_SELECTOR,
            "div[role='main'] div[data-review-id] span, "
            "div[role='main'] div[data-review-id] div",
        )

        seen = 0
        for node in review_text_nodes:
            text = (node.text or "").strip()
            if len(text) < 15:
                continue
            seen += 1
            print(f"  review {seen}: {text}")
            if seen >= MAX_REVIEWS_PER_PLACE:
                break

        if seen == 0:
            print("  review:  (not found)")
        print()
finally:
    browser.quit()
