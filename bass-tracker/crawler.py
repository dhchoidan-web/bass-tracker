from playwright.sync_api import sync_playwright

URL = "https://www.mule.co.kr/bbs/market/sell?page=1&map=list&mode=gallery&ct1=%EB%B2%A0%EC%9D%B4%EC%8A%A4"

def clean_price(p):
    return int(p.replace(",", "").replace("원","").strip())

def crawl():
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(URL, timeout=60000)

        page.wait_for_selector(".market_item")

        items = page.query_selector_all(".market_item")

        for item in items:
            try:
                title = item.query_selector(".title").inner_text()
                price = clean_price(item.query_selector(".price").inner_text())
                link = item.query_selector("a").get_attribute("href")

                results.append({
                    "title": title,
                    "price": price,
                    "link": link
                })
            except:
                continue

        browser.close()

    return results

