from PIL import Image
def get_position():
    img = Image.open("game.png").resize((1280, 720), Image.NEAREST)
    print(img.size)
    white_xs=[]
    ball_xs = []
    ball_ys = []
    for y in range(615, 616):
        for x in range(345, 940):
            colour = img.getpixel((x, y))
            if colour[0] > 200:
                white_xs.append(x)
    if len(white_xs) == 0:
        paddle_x = 640
    else:
        paddle_x = (white_xs[0] + white_xs[-1]) / 2
    print(paddle_x)
    for y in range(104, 605, 5):
        for x in range(345, 940, 5):
            colour = img.getpixel((x, y))
            if colour[0] > 200 and colour[1] > 200 and colour[2] > 200:
                ball_xs.append(x)
                ball_ys.append(y)
    print(ball_xs)
    print(ball_ys)
    print(len(ball_xs))
    if len(ball_xs) == 0:
        ball_x = 561
        ball_y = 300
    else:
        ball_x = sum(ball_xs) / len(ball_xs)
        ball_y = sum(ball_ys) / len(ball_ys)
    print(ball_x)
    print(ball_y)
    if ball_x < paddle_x:
        print("Move paddle left")
    elif ball_x == paddle_x:
        print("Paddle is at the right position")
    else:
        print("Move paddle right")
    return ball_x, ball_y, paddle_x
