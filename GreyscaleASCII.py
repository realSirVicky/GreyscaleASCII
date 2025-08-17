from PIL import Image, ImageSequence
import os
import time 
import shutil

def GetImage(imageName):
    return Image.open(imageName)

def ConvertToGrayscale(Image):
    return Image.convert("L")

ASCII_CHARS = r"@#S%*+=-:. "

def LoadFrame(Image):
    Image = Image.convert("RGB")
    Width, Height = Image.size;
    Grayscale = ConvertToGrayscale(Image)

    ascii_width = 100
    aspect_ratio = Height / Width
    ascii_height = int(aspect_ratio * ascii_width * 0.5)
    Resized = Grayscale.resize((ascii_width, ascii_height))

    PixelMap = Resized.load()

    finalString = ""

    for y in range(ascii_height):
        for x in range(ascii_width):
            pixel = PixelMap[x, y]
            ascii_char = ASCII_CHARS[pixel * len(ASCII_CHARS) // 256]
            finalString = finalString + ascii_char

        finalString = finalString + "\n"

    ##os.system('cls')
    print("\033[H", end='')
    print(finalString, end='', flush=True)


def GIFSequence(GIF):
    for i, frame in enumerate(ImageSequence.Iterator(GIF)):
        duration = frame.info.get('duration', 100)
        LoadFrame(frame)
        time.sleep(duration / 1000);

def LoadGIF(filePath, loop):
    GIF = GetImage(filePath)

    if loop:
        while True:
            GIFSequence(GIF)
    else:
        GIFSequence(GIF)

def LoadImage(filePath):
    Image = GetImage(filePath)
    LoadFrame(Image)


os.system('cls')
path = input("Enter file path: ")
filePath = r""+path
os.system('cls')
LoadImage(filePath)


"LoadImage(filePath)
