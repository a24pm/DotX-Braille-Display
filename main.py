from braille_converter import convert_text
from display import BrailleDisplay
from pdf_reader import read_pdf

print("1. Manual Input")
print("2. Auto Read PDF (sample.pdf from project folder)")

choice = input("Select option: ")

if choice == "1":
    text = input("Enter text: ")

elif choice == "2":
    text = read_pdf("sample.pdf")

    if text == "":
        print("PDF could not be read.")
        exit()

else:
    print("Invalid choice")
    exit()

data = convert_text(text)

display = BrailleDisplay()
display.draw(data)
display.run()
