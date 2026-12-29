
from PIL import Image, ImageDraw, ImageFont
import math

#chars = """$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,"^'. `"""[::-1]
#chars = "#Wo-. "[::-1]
chars = "@%#*+=-:. "[::-1]

charArray = list(chars)
charLength = len(charArray)
interval = charLength / 256

scaleFactor = 0.5

# Load font and measure character dimensions
fnt = ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', 12)

oneCharWidth = int(fnt.getlength("A"))
bbox = fnt.getbbox("A")
oneCharHeight = bbox[3] - bbox[1]

def getChar(inputInt):
    return charArray[math.floor(inputInt * interval)]

families = [" .", ":-", "=+*", "#%@"]

scaleFactor = 0.6

# Load font and measure character dimensions
fnt = ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', 12)

oneCharWidth = int(fnt.getlength("A"))
bbox = fnt.getbbox("A")
oneCharHeight = bbox[3] - bbox[1]

def getChar(h, i, j, frame):
    family = families[h * len(families) // 256]
    offset = (i * 3 + j * 7) % len(family)
    return family[(frame + offset) % len(family)]

#text_file = open("Output.txt", "w")

im = Image.open("ny.jpeg").convert("RGB")

width, height = im.size

# Resize image
im = im.resize(
    (int(scaleFactor * width),
     int(scaleFactor * height * (oneCharWidth / oneCharHeight))),
    Image.Resampling.NEAREST
)

width, height = im.size
pix = im.load()

cells = []
for i in range(height):
    row = []
    for j in range(width):
        r, g, b = pix[j, i]
        h = int(255 * (((r + g + b) / 3) / 255) ** 0.15)
        row.append((r, g, b, h))
    cells.append(row)

#print(cells[0][0])

#old code>>
# Create output image
# outputImage = Image.new(
#     'RGB',
#     (oneCharWidth * width, oneCharHeight * height),
#     color=(0, 0, 0)
# )

# Create drawing object
#d = ImageDraw.Draw(outputImage)

# print(width, height)

# for i in range(height):
#     for j in range(width):

#         r, g, b = pix[j, i]

#         h = int(r / 3 + g / 3 + b / 3)
#         h = min(255, int(h * 1.5))

#         pix[j, i] = (h, h, h)

#         char = getChar(h)

#         text_file.write(char)

#         d.text(
#             (j * oneCharWidth, i * oneCharHeight),
#             char,
#             font=fnt,
#             fill=(r, g, b)
#         )

#     text_file.write('\n')

# #text_file.close()

# outputImage.save('output.png')

def render_frame(frame):
    img = Image.new('RGB', (oneCharWidth * width, oneCharHeight * height), (0, 0, 0))
    d = ImageDraw.Draw(img)
    for i in range(height):
        for j in range(width):
            r, g, b, h = cells[i][j]
            d.text((j * oneCharWidth, i * oneCharHeight),
                   getChar(h, i, j, frame), font=fnt, fill=(r, g, b))
    return img

frames = [render_frame(f) for f in range(12)]

frames[0].save('output.gif', save_all=True, append_images=frames[1:],
               duration=150, loop=0)