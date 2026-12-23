from typing import cast

import pymupdf


def extract_text_from_pdf(resume):
    with pymupdf.open(stream=resume.read(), filetype="pdf") as document:
        text = ""

        for page in document.pages():
            text += cast(str, page.get_text("text"))

    return text
