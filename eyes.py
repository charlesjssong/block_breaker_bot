from PIL import Image
img = Image.open("game.png")
print(img.size)
for y in range(102, 660):
    
    for x in range(345, 866):
        colour = img.getpixel((x, y))
        if colour[0] > 200:
            print(x,y)
    
            
      