import tkinter as tk
import time
from braille_converter import pattern_to_array
from speech import speak

CELLS = 5


class BrailleDisplay:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("DotX Braille Display")
        self.root.geometry("950x420")

        self.canvas = tk.Canvas(self.root, width=900, height=300, bg="#f2f2f2")
        self.canvas.pack()

        self.cells = []
        self.labels = []

        start_x = 100
        gap = 160

        for c in range(CELLS):
            x = start_x + c * gap

            positions = [
                (x, 70), (x, 140), (x, 210),
                (x + 45, 70), (x + 45, 140), (x + 45, 210)
            ]

            cell = [
                self.canvas.create_oval(
                    px - 14, py - 14,
                    px + 14, py + 14,
                    fill="white",
                    outline="black"
                )
                for px, py in positions
            ]

            self.cells.append(cell)

            lbl = tk.Label(self.root, text="", font=("Arial", 16, "bold"))
            lbl.place(x=x + 15, y=260)
            self.labels.append(lbl)

    def ease(self, dot, target):
        steps = 6
        for i in range(steps):
            t = i / steps
            size = 14 + (8 * t if target else 8 * (1 - t))

            x1, y1, x2, y2 = self.canvas.coords(dot)
            cx = (x1 + x2) / 2
            cy = (y1 + y2) / 2

            self.canvas.coords(dot, cx - size, cy - size,
                               cx + size, cy + size)

            self.canvas.itemconfig(
                dot,
                fill="black" if target else "white"
            )

            self.root.update()
            time.sleep(0.01)

    def draw(self, data):

        index = 0

        while index < len(data):

            chunk = data[index:index + CELLS]

            for c in range(CELLS):

                if c < len(chunk):
                    pattern, label = chunk[c]

                    # Draw braille dots
                    if pattern is not None:
                        arr = pattern_to_array(pattern)
                        for i, v in enumerate(arr):
                            self.ease(self.cells[c][i], v)
                    else:
                        for d in self.cells[c]:
                            self.ease(d, 0)

                    self.labels[c].config(text=label)
                    self.root.update()

                    # 🔊 Speak each letter safely
                    if label == "CAP":
                        speak("capital")
                    elif label == "#":
                        speak("number")
                    elif label != "":
                        speak(label)

                else:
                    for d in self.cells[c]:
                        self.ease(d, 0)
                    self.labels[c].config(text="")

            time.sleep(0.6)   # pacing control

            self.clear_all()
            self.root.update()
            time.sleep(0.3)

            index += CELLS

    def clear_all(self):
        for c in range(CELLS):
            for d in self.cells[c]:
                self.ease(d, 0)
            self.labels[c].config(text="")

    def run(self):
        self.root.mainloop()
