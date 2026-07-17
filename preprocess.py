import cv2
import os
import numpy as np

PROCESSED_FOLDER = "processed"
ROWS_FOLDER = "rows"

os.makedirs(PROCESSED_FOLDER, exist_ok=True)
os.makedirs(ROWS_FOLDER, exist_ok=True)


def preprocess_image(input_path):

    image = cv2.imread(input_path)

    image = cv2.resize(image, None, fx=2, fy=2)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray, (3,3), 0)

    thresh = cv2.adaptiveThreshold(
        blur,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        31,
        15
    )

    processed_path = os.path.join(PROCESSED_FOLDER, "processed.png")

    cv2.imwrite(processed_path, thresh)

    return image, thresh