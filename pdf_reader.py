import PyPDF2


def read_pdf(file_name="sample.pdf"):
    text = ""

    try:
        with open(file_name, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted
    except FileNotFoundError:
        print(f"ERROR: {file_name} not found in project folder.")
        return ""

    return text
