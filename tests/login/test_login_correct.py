import sys
import os

# Add the root project directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from playwright_config import CONFIG
import pytest


@pytest.mark.asyncio
async def test_login_correct(page):
            # Fill in the login form
        await page.fill('input[name="username"]', CONFIG["username"])
        await page.fill('input[name="password"]', CONFIG["password"])

        # Submit the login form
        await page.click('button[type="submit"]')

        # Wait for a successful login by checking for the success message
        await page.wait_for_selector('div.flash.success')

        # Assert login success by checking for the success message
        assert await page.is_visible('div.flash.success')

        # Take a screenshot after login
        os.makedirs(CONFIG["screenshot_path"], exist_ok=True)
        await page.screenshot(path=f"{CONFIG['screenshot_path']}login_success.png")

