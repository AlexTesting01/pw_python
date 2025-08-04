import sys
import os
import numpy as np
from PIL import Image
import logging

# Add the root project directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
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
    await page.wait_for_selector("div.flash.success")

    # Assert login success by checking for the success message
    assert await page.is_visible("div.flash.success")

    # Screenshot paths
    actual_path = os.path.join(CONFIG["screenshot_path"], "login_success2.png")
    expected_path = os.path.join(CONFIG["expected_screenshots"], "login_success2.png")
    diff_path = os.path.join(CONFIG["screenshot_path"], "diff.png")

    # Make sure output dir exists
    os.makedirs(CONFIG["screenshot_path"], exist_ok=True)

    # Save the screenshot
    await page.screenshot(path=actual_path)

    # Compare screenshots
    assert images_are_similar(
        expected_path,
        actual_path,
        diff_path=diff_path,
        pixel_threshold=10,  # allow small per-pixel brightness variations
        max_diff_pixels=500,  # tolerate pixels different
    ), "Visual regression detected: screenshots differ!"


def images_are_similar(
    expected_path, actual_path, diff_path=None, pixel_threshold=5, max_diff_pixels=100
):
    img1 = Image.open(expected_path).convert("RGB")
    img2 = Image.open(actual_path).convert("RGB")

    # Ensure images are the same size
    if img1.size != img2.size:
        print(f"Image sizes differ: {img1.size} vs {img2.size}")
        return False

    arr1 = np.array(img1)
    arr2 = np.array(img2)

    # Calculate absolute difference
    diff = np.abs(arr1.astype("int16") - arr2.astype("int16"))
    mask = np.any(diff > pixel_threshold, axis=2)  # shape: (height, width)

    diff_pixels = np.sum(mask)

    if diff_path:
        # Save a visible diff
        highlight = np.zeros_like(arr1)
        highlight[mask] = [255, 0, 0]  # red where different
        Image.fromarray(highlight).save(diff_path)

    if diff_pixels > max_diff_pixels:
        logging.error(
            f"Image difference too high: {diff_pixels} pixels differ (allowed: {max_diff_pixels})"
        )
        return False

    return True
