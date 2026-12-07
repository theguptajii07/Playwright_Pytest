from playwright.sync_api import sync_playwright
import subprocess

with sync_playwright() as playwright:
    subprocess.run(["python", "Signin.py"])