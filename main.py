import cv2
from PIL import Image

image_path = "cat.jpg"
cat_face_cascade = cv2.CascadeClassifier("haarcascade_righteye_2splits.xml")
image = cv2.imread(image_path)
cat_face = cat_face_cascade.detectMultiScale(image)
cat = Image.open(image_path)
pirate = Image.open("pirate.png")
cat = cat.convert("RGBA")
pirate = pirate.convert("RGBA")
for (x, y, w, h) in cat_face:
    pirate = pirate.resize((w, int(h / 3)))
cat.paste(pirate, (x, int(y + h / 4)), pirate)
cat.save("cat_with_pirate_glasses.png")
cat_with_pirate_glasses = cv2.imread("cat_with_pirate_glasses.png")
cv2.imshow("Cat_with_pirate_glasses", cat_with_pirate_glasses)
cv2.waitKey()
