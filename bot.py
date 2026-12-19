from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com/fbx?fbx=block_breaker")
    print(page.title())
    page.keyboard.down("ArrowRight")
    page.wait_for_timeout(500)
    page.keyboard.up("ArrowRight")
    for i in range(5):
        page.keyboard.press("ArrowUpx")
        page.keyboard.down("ArrowLeft")
        page.wait_for_timeout(1000)
        page.keyboard.up("ArrowLeft")
        page.keyboard.down("ArrowRight")
        page.wait_for_timeout(1000)
        page.keyboard.up("ArrowRight")
        
    page.screenshot(path="game.png")
    page.wait_for_timeout(60000000000)
    browser.close()