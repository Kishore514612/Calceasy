import cv2
import os
import numpy as np

ROWS_FOLDER = "rows"

os.makedirs(ROWS_FOLDER, exist_ok=True)


def extract_rows(original, binary):

    horizontal_kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT,
        (100,1)
    )

    horizontal = cv2.morphologyEx(
        binary,
        cv2.MORPH_OPEN,
        horizontal_kernel,
        iterations=2
    )

    contours, _ = cv2.findContours(
        horizontal,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    ys = []

    for cnt in contours:

        x,y,w,h = cv2.boundingRect(cnt)

        if w > original.shape[1] * 0.5:
            ys.append(y)

    ys = sorted(list(set(ys)))

    row_paths = []

    for i in range(len(ys)-1):

        top = ys[i]
        bottom = ys[i+1]

        if bottom-top < 25:
            continue

        row = original[top:bottom,:]

        filename = os.path.join(
            ROWS_FOLDER,
            f"row_{i}.png"
        )

        cv2.imwrite(filename,row)

        row_paths.append(filename)

    return row_paths