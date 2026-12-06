import re

import pandas as pd
from playwright.sync_api import sync_playwright

URL = "https://practice.expandtesting.com/bmi"
EXCEL = r"sheets\bmi-sheet.xlsx"

df = pd.read_excel(EXCEL)
data = df.to_dict(orient="records")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(URL, wait_until="domcontentloaded")

    result = page.locator("#divResult")

    for i, row in enumerate(data):
        name = str(row["name"])
        gender = "Female" if "female" in str(row["gender"]).lower() else "Male"
        age = str(row["age"])
        height = str(row["height"])
        weight = str(row["weight"])

        print(f"[{i}] {name}: ", end="")
        try:
            page.get_by_role("button", name="Clear", exact=True).click()
            result.wait_for(state="hidden")

            page.get_by_label("Gender", exact=True).select_option(gender)
            page.get_by_label("Age (ages: 2 - 120)", exact=True).fill(age)
            page.get_by_label("Height (cm)", exact=True).fill(height)
            page.get_by_label("Weight (kg)", exact=True).fill(weight)

            page.get_by_role("button", name="Calculate", exact=True).click()
            result.wait_for(state="visible")

            details = result.inner_text()
            details = '\n'.join(x for x in details.splitlines() if x)
            print(f"{details}\n")

            bmi_text = page.locator("#BMI").inner_text()
            bmi_match = re.search(r"BMI is (\d+\.\d+) kg/m2 \((.*)\)", bmi_text)
            bmi = float(bmi_match.group(1)) # pyright: ignore
            bmi_category = bmi_match.group(2)   #pyright:ignore

            bodyfat_text = page.locator("#bfat").inner_text()
            bodyfat_match = re.search(r"Body Fat is (\d+\.\d+)", bodyfat_text)
            bodyfat = float(bodyfat_match.group(1)) # pyright: ignore

            row["bmi"] = bmi
            row["bmi_category"] = bmi_category
            row["bodyfat"] = bodyfat

        except Exception as exc:
            print(f"ERROR: {exc}\n")

    df = pd.DataFrame(data)
    df.to_excel(EXCEL, index=False)
    print(f"Saved to {EXCEL}")

    browser.close()


'''
from playwright.sync_api import sync_playwright
URL = "https://practice.expandtesting.com/bmi"
p = sync_playwright().start()
browser = p.chromium.launch(headless=False, slow_mo=500)
page = browser.new_page()
page.goto(URL, wait_until="domcontentloaded")

'''
