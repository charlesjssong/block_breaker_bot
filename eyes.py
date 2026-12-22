from PIL import Image
def get_position():
    img = Image.open("game.png")
    print(img.size)
    white_xs=[]
    ball_xs = []
    for y in range(615, 616):
        for x in range(345, 940):
            colour = img.getpixel((x, y))
            if colour[0] > 200:
                white_xs.append(x)
    paddle_x = (white_xs[0] + white_xs[-1]) / 2
    print(paddle_x)
    for y in range(104, 605):
        for x in range(345, 940):
            colour = img.getpixel((x, y))
            if colour[0] > 200 and colour[1] > 200 and colour[2] > 200:
                ball_xs.append(x)       
    print(ball_xs)
    print(len(ball_xs))                                                                                                
    ball_x = sum(ball_xs) / len(ball_xs)
    print(ball_x)
    if ball_x < paddle_x:
        print("Move paddle left")
    elif ball_x == paddle_x:
        print("Paddle is at the right position")
    else:
        print("Move paddle right")
        return ball_x, paddle_x
print(get_position())