import  re
from playwright.async_api import expect
def test_google_search(page):
    page.wait_for_timeout(3000)
    page.goto("https://google.com/ncr")

    try:
        page.get_by_role("button", name="Accept all").click(timeout="5000")
    except Exception as e:
        print("No popup to accept")

    page.get_by_role("combobox", name="Search").fill("Playwright Python")
    page.keyboard.press(key="Enter")
    expect(page).to_have_title(re.compile("Playwright",re.IGNORECASE))
