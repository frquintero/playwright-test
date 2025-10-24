from playwright.sync_api import Page, expect

def test_navigate_to_url(page: Page):
    """Navigate to a URL"""
    page.goto("https://example.com")
    expect(page).to_have_title("Example Domain")

def test_click_element(page: Page):
    """Click an element using CSS selector and role-based locator"""
    page.goto("https://the-internet.herokuapp.com/")
    # Click using CSS selector
    page.click("a[href='/abtest']")
    expect(page).to_have_url("https://the-internet.herokuapp.com/abtest")
    # Go back
    page.go_back()

    # Click using role-based locator
    page.get_by_role("link", name="Checkboxes").click()
    expect(page).to_have_url("https://the-internet.herokuapp.com/checkboxes")

def test_type_text(page: Page):
    """Type text into an input field"""
    page.goto("https://the-internet.herokuapp.com/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    # Verify text was entered
    expect(page.locator("#username")).to_have_value("tomsmith")
    expect(page.locator("#password")).to_have_value("SuperSecretPassword!")

def test_wait_for_elements(page: Page):
    """Wait for elements to appear or disappear"""
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")
    page.click("button")
    # Wait for loading spinner to disappear
    page.wait_for_selector("#loading", state="hidden")
    # Then verify the text appears
    expect(page.get_by_text("Hello World!")).to_be_visible()

def test_take_screenshot(page: Page):
    """Take a screenshot of the page"""
    page.goto("https://example.com")
    page.screenshot(path="example_screenshot.png")
    # Screenshot saved to current directory
    expect(page.locator("h1")).to_have_text("Example Domain")

def test_assertions(page: Page):
    """Various assertion examples"""
    page.goto("https://the-internet.herokuapp.com/")
    # Check if text is visible
    expect(page.get_by_text("Welcome to the-internet")).to_be_visible()
    # Check URL
    expect(page).to_have_url("https://the-internet.herokuapp.com/")
    # Check element attribute
    expect(page.locator("h1")).to_have_text("Welcome to the-internet")
    # Check element is not visible
    expect(page.locator("#nonexistent")).not_to_be_visible()
