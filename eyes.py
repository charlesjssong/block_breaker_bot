from PIL import Image
img = Image.open("game.png")
print(img.size)
white_xs=[]
ball_xs = []
for y in range(615, 616):
    for x in range(0, img.width):
        colour = img.getpixel((x, y))
        if colour[0] > 200:
            white_xs.append(x)
            paddle_x = (white_xs[0] + white_xs[-1]) / 2
            print(paddle_x)
            
      