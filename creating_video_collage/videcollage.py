import cv2
import os
from PIL import Image

path = "images"
total_width = 0
total_height = 0

#for loop to get all images in the folder
for file in os.listdir(path):
    img = Image.open(os.path.join(path,file))
    width,height = img.size
    print(width,height)
    total_width += width
    total_height += height

print(os.listdir(path))

number_of_images = len(os.listdir(path))
mean_width = total_width//number_of_images
mean_height = total_height//number_of_images

for file in os.listdir(path):
    img = Image.open(os.path.join(path,file))