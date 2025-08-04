import sys
import os

# Add the root project directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import re
from playwright_config import CONFIG
import pytest



# Function to check if password matches the required pattern
@pytest.mark.asyncio
def validate_password(password):
    pattern = r'^(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*])(?=.*[a-z]).{8,}$'
    return bool(re.match(pattern, password))


@pytest.mark.asyncio
async def test_login_wrong(page):
        # Fill in the login form
        await page.fill('input[name="username"]', CONFIG["username"])
        await page.fill('input[name="password"]', CONFIG["password1"])

        # Validate that the password meets the pattern
        assert validate_password(CONFIG["password1"]), "Password does not meet the required pattern!"

        # Submit the login form
        await page.click('button[type="submit"]')
        

