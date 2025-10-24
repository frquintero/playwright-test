# Playwright Beginner Guide (Python) - The 101 Essentials

## What is Playwright?

Playwright is an open-source framework for end-to-end testing of modern web applications. It provides a powerful API for automating web browsers like Chromium, Firefox, and WebKit, allowing you to simulate user interactions, verify UI behavior, and test web functionality across different browsers and devices.

## Why Use Playwright for Browser Automation Testing?

- **Cross-browser compatibility**: Test your web app across multiple browsers (Chrome, Firefox, Safari) with the same codebase
- **Native mobile emulation**: Test mobile web experiences using Chrome for Android and Mobile Safari
- **Headless and headed modes**: Run tests without UI for CI/CD, or with browser windows for debugging
- **Auto-waiting**: Automatically waits for elements to be ready before interacting, reducing flaky tests
- **Rich tooling**: Built-in test runner, assertions, screenshots, videos, and trace viewer
- **Python support**: Use familiar Python syntax with pytest integration for writing tests

## Key Concepts (Definitions)

- **Browser**: A browser instance (Chromium, Firefox, WebKit) that Playwright controls
- **BrowserContext**: An isolated browser session with its own cookies, storage, and pages (like incognito mode)
- **Page**: Represents a single tab or window in the browser
- **Locator**: A way to find elements on a page using CSS selectors, text content, roles, etc.
- **Action**: User interactions like clicking, typing, hovering, or navigating
- **Assertion**: Verifying that the page state matches expectations
- **Fixture**: Reusable setup code (in pytest, provides page/browser instances to tests)

## How to Install Playwright (Python)

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step-by-Step Installation

1. **Install the pytest plugin**:
   ```bash
   pip install pytest-playwright
   ```

2. **Install browser binaries**:
   ```bash
   playwright install
   ```
   This downloads Chromium, Firefox, and WebKit browsers.

3. **Verify installation** (optional):
   ```bash
   playwright --version
   ```

## How to Write Your First Test

Create a file named `test_example.py` in your project directory:

```python
import re
from playwright.sync_api import Page, expect

def test_has_title(page: Page):
    page.goto("https://playwright.dev/")
    # Expect the page title to contain "Playwright"
    expect(page).to_have_title(re.compile("Playwright"))

def test_get_started_link(page: Page):
    page.goto("https://playwright.dev/")
    # Click the "Get started" link
    page.get_by_role("link", name="Get started").click()
    # Expect to see an "Installation" heading
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()
```

## How to Run Tests

### Basic Execution
Run all tests in the current directory:
```bash
pytest
```

### Common Options
- Run tests in a specific browser:
  ```bash
  pytest --browser chromium
  ```
- Run tests with browser UI visible (headed mode):
  ```bash
  pytest --headed
  ```
- Run a specific test file:
  ```bash
  pytest test_example.py
  ```
- Run a single test:
  ```bash
  pytest test_example.py::test_has_title
  ```

## How to Update Playwright

Keep Playwright and browsers up to date:
```bash
pip install pytest-playwright playwright -U
playwright install --with-deps
```

## Basic Browser Interactions (How-To Examples)

### Navigate to a URL
```python
page.goto("https://example.com")
```

### Click an element
```python
page.click("button#submit")
# Or using locator
page.get_by_role("button", name="Submit").click()
```

### Type text
```python
page.fill("input[name='username']", "myusername")
```

### Wait for elements
```python
# Playwright auto-waits, but you can explicitly wait:
page.wait_for_selector(".loading-spinner", state="hidden")
```

### Take a screenshot
```python
page.screenshot(path="screenshot.png")
```

### Assertions
```python
expect(page.get_by_text("Welcome")).to_be_visible()
expect(page).to_have_url("https://example.com/dashboard")
```

## Configuration (Optional)

Create a `pytest.ini` or `pyproject.toml` for custom configuration:

```ini
[tool:pytest]
testpaths = tests
addopts = --browser chromium --browser firefox
```

## Debugging Tips

- Use `--headed` to see browser interactions
- Add `page.pause()` in tests to inspect state
- Use `page.screenshot()` to capture failures
- Check the trace viewer: `pytest --tracing on`

## Next Steps

- Explore [locators](/python/docs/locators) for finding elements
- Learn about [assertions](/python/docs/test-assertions) for verification
- Set up [CI/CD](/python/docs/ci-intro) for automated testing
- Use [codegen](/python/docs/codegen) to generate tests from interactions

This guide covers the fundamentals to get you started with Playwright testing in Python. As you build more complex tests, refer to the [official documentation](https://playwright.dev/python/docs/intro) for advanced features.
