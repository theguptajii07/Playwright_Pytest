from asyncio import timeout
from os import getenv

from playwright.sync_api import sync_playwright, expect
from dotenv import load_dotenv

load_dotenv()

with sync_playwright() as playwright:
    # Launch a browser
    browser = playwright.chromium.launch(headless=False, slow_mo=5000)
    context = browser.new_context()

    # Create a new page
    page = browser.new_page()

    # Visit the playwright website
    page.goto("https://dashboard.fieldassist.io/")

    expect(page.get_by_role('button').visible)

    # Locate a link element with "Docs" text
    docs_button = page.get_by_role('button', name='Sign in to Dashboard')
    docs_button.click()

    print("Sign in:", page.url)

    page.get_by_placeholder("Enter your email or phone number").fill(getenv("FA_EMAIL"))
    page.get_by_placeholder("Enter your password").fill(getenv("FA_PASSWORD"))

    Signin = page.get_by_role('button', name='Sign In')
    Signin.click()

    try:
        expect(page).to_have_url("https://dashboard.fieldassist.io/multiple-sessions")
        print("Landing page appeared!")
        page.get_by_role('button', name="Logout All Active Sessions").click()

    except AssertionError:
        print("Sign in failed because of multiple sessions.")

    page.wait_for_load_state("networkidle")

    context.storage_state(
        path =".auth/storage_state.json",
    )

    browser.close()