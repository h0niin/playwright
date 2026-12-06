import pandas as pd
from playwright.sync_api import sync_playwright

URL = "https://practice.expandtesting.com/form-validation"
EXCEL = "sheets/form-sheet.xlsx"

df = pd.read_excel(EXCEL)

data = df.to_dict(orient="records")
# [{'name': 'x', 'number': 'x', 'date': Timestamp('x'), 'method': 'x'}, {...}]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()

    for i, row in enumerate(data):

        name_input = str(row["name"])
        number_input = str(row["number"])
        date_input = row["date"].strftime("%Y-%m-%d")
        method_input = "card" if "card" in str(row["method"]).lower() else "cashondelivery"

        # print(name_input, number_input, date_input, method_input)
        page.goto(URL, wait_until="domcontentloaded")

        page.get_by_role("textbox", name="Contact Name").fill(name_input)

        page.get_by_role("textbox", name="Contact number PickUp Date").fill(number_input)

        page.locator("input[name=\"pickupdate\"]").fill(date_input)

        page.get_by_label("Payment Method").select_option(method_input)

        page.get_by_role("button", name="Register").click()

        print(f"[{i}] {name_input} registration complete")

    browser.close()


'''
from playwright.sync_api import sync_playwright
URL = "https://practice.expandtesting.com/form-validation"
p = sync_playwright().start()
browser = p.chromium.launch(headless=False, slow_mo=500)
page = browser.new_page()
page.goto(URL)

'''
