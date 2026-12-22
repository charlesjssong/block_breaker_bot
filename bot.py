from eyes import get_position
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com/fbx?fbx=block_breaker")
    print(page.title())
    page.keyboard.press("ArrowUp")
    page.wait_for_timeout(300)
    for i in range(1000):
        page.screenshot(path="game.png")
        page.keyboard.press("ArrowUp") ###delete this line if you want to play the game yourself
        ball_x, paddle_x = get_position()
        if ball_x < paddle_x:
            page.keyboard.down("ArrowLeft")
            page.wait_for_timeout(100)
            page.keyboard.up("ArrowLeft")
        elif ball_x == paddle_x:
            page.wait_for_timeout(100)
        else:
            page.keyboard.down("ArrowRight")
            page.wait_for_timeout(100)
            page.keyboard.up("ArrowRight")
    
    print("photo taken")
    page.wait_for_timeout(18000000)
    browser.close()