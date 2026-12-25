from eyes import get_position
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(device_scale_factor=2)
    page.goto("https://www.google.com/fbx?fbx=block_breaker")
    print(page.title())
    page.keyboard.press("ArrowUp")
    page.wait_for_timeout(300)
    for i in range(1000):
        screenshot = page.screenshot(path="game.png", scale="css")
        page.keyboard.press("ArrowUp") ###delete this line if you want to play the game yourself
        ball_x, ball_y, paddle_x = get_position()
        if ball_x < paddle_x - 40:
            page.keyboard.up("ArrowRight")
            page.keyboard.down("ArrowLeft")
        elif ball_x < paddle_x + 40:
            page.keyboard.up("ArrowLeft")
            page.keyboard.up("ArrowRight")
            page.wait_for_timeout(30)
        else:
            page.keyboard.up("ArrowLeft")
            page.keyboard.down("ArrowRight")
    
    print("photo taken")
    page.wait_for_timeout(18000000)
    browser.close()