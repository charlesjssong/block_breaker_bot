from PIL import Image
img = Image.open("game.png")
print(img.size)
for y in range(102, 660):
    colour = img.getpixel((800, y))
    if colour[0] > 200:
        print(x,y)
    for x in range(340, 871):
        colour = img.getpixel((x, y))
            
      