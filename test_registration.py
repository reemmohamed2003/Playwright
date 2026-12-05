
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False,
        slow_mo=700
    )

    page = browser.new_page()

    html_path = Path("practice.html").resolve()

    print("Step 1: Opening page...")
    page.goto(html_path.as_uri())

    print("Step 2: Inspect the page!")
    page.pause()

    print("Step 3: Filling the form...")
    page.get_by_label("Name").fill("Reem")
    page.get_by_label("Email").fill("reem@gmail.com")

    print("Step 4: Selecting Egypt...")
    page.get_by_label("Country").select_option("eg")

    print("Step 5: Checking terms...")
    page.get_by_label("Agree to Terms").check()

    print("Step 6: Clicking Register...")
    page.get_by_role("button", name="Register").click()

    print("Step 7: Checking result...")
    
    expect(
    page.get_by_role(
        "heading",
        name="Please complete all fields"
    )
          ).to_be_visible()

    print("All tests passed!")

    input("Press Enter to close browser...")

    browser.close()
