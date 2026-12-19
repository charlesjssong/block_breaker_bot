from PIL import Image
img = Image.open("game.png")
print(img.size)
white_xs=[]
ball_xs = []
for y in range(615, 616):
    for x in range(345, 866):
        colour = img.getpixel((x, y))
        if colour[0] > 200:
            white_xs.append(x)
        if colour[0] < 100 and colour[1] < 100 and colour[2] < 100:
            ball_xs.append(x)
paddle_x = (white_xs[0] + white_xs[-1]) / 2
print(paddle_x)
for y in range(102, 605):
    for x in range(345, 866):
        colour = img.getpixel((x, y))
        if colour[0] < 100 and colour[1] < 100 and colour[2] < 100:
            ball_xs.append(x)
    
            
      