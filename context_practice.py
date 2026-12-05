
from playwright.sync_api import sync_playwright

from pathlib import Path


with sync_playwright() as p:

    # 1. Launch one browser
    browser = p.chromium.launch(
        headless=False,
        slow_mo=500
    )

    # 2. Create Student Context
    student_context = browser.new_context()

    # 3. Create Teacher Context
    teacher_context = browser.new_context(

    # 4. Create a page inside each context
    student_page = student_context.new_page()

    teacher_page = teacher_context.new_page()

    # 5. Open the same page in both
    html_path = Path("practice.html").resolve()

    student_page.goto(html_path.as_uri())

    teacher_page.goto(html_path.as_uri())

    # 6. Student fills the form
    student_page.get_by_label("Name").fill("Mona")

    student_page.get_by_label("Email").fill(
        "student@gmail.com"
    )

    # 7. Teacher fills the form
    teacher_page.get_by_label("Name").fill("Ahmed")

    teacher_page.get_by_label("Email").fill(
        "teacher@gmail.com"
    )

    # 8. Print values from both pages
    print(
    "Student sees:",
    student_page.get_by_label("Name").input_value()
)

    print(
    "Teacher sees:",
    teacher_page.get_by_label("Name").input_value()
)

    # 9. Check isolation
    print("Number of contexts:", len(browser.contexts))

    input("Press Enter to close...")

    # 10. Close contexts and browser
    student_context.close()

    teacher_context.close()

    browser.close()
