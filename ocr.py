from paddleocr import PaddleOCR
import re

ocr = PaddleOCR(
    use_angle_cls=True,
    lang="en"
)

course_pattern = re.compile(r"[A-Z]{2}\d{2}[A-Z]\d{2}")

grades = {
    "O","A+","A","B+","B","C","RA"
}


def extract_row(row_path):

    result = ocr.ocr(row_path, cls=True)

    if not result or not result[0]:
        return None

    words = []

    for line in result[0]:

        text = line[1][0].strip()

        text = text.upper()

        text = text.replace("#","+")
        text = text.replace("+9","B+")

        words.append(text)

    code = None
    grade = None

    subject = []

    for word in words:

        if course_pattern.fullmatch(word):
            code = word
            continue

        if word in grades:
            grade = word
            continue

        if word.isdigit():
            continue

        if "." in word:
            continue

        subject.append(word)

    if code is None:
        return None

    return {
        "code":code,
        "subject":" ".join(subject),
        "grade":grade
    }