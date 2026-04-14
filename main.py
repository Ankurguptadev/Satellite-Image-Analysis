import cv2 as cv
import os

input_folder = "Images"
output_folder = "Outputs"

os.makedirs(output_folder, exist_ok=True)

for fd in os.listdir(input_folder):
    path = os.path.join(input_folder, fd)
    img = cv.imread(path)

    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    blur = cv.GaussianBlur(gray, (7, 7), 0)
    canny = cv.Canny(blur, 100, 200)

    _, thresh = cv.threshold(gray, 125, 255, cv.THRESH_BINARY)

    contours, _ = cv.findContours(thresh, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

    contour_img = img.copy()
    cv.drawContours(contour_img, contours, -1, (0, 255, 0), 3)

    name = fd.split('.')[0]
    cv.imwrite(f"{output_folder}/{name}_gray.jpg", gray)
    cv.imwrite(f"{output_folder}/{name}_edges.jpg", canny)
    cv.imwrite(f"{output_folder}/{name}_thresh.jpg", thresh)
    cv.imwrite(f"{output_folder}/{name}_contours.jpg", contour_img)


