# DotX – Refreshable Braille Display Simulation

DotX is a Python-based simulation of a refreshable Braille display system.  
The application converts text into 6-dot Braille patterns and visually animates raised pins while providing synchronized audio feedback.

---

## 🚀 Features

- Text to 6-dot Braille conversion
- Animated Braille cell visualization
- Letter-by-letter speech output
- Capital and number sign handling
- PDF text extraction support

---

## 🛠 Technologies Used

- Python 3.11
- Tkinter (GUI)
- Windows Speech Synthesizer (PowerShell)
- PyPDF2

---

## ▶ How to Run (Step-by-Step)

### 1️⃣ Install Python
- Download Python 3.10 or 3.11 from: https://www.python.org/downloads/
- During installation, make sure to check **"Add Python to PATH"**
    To verify installation, open Command Prompt and run: python --version
    It should display a version like: Python 3.11.x
### 2️⃣ Download the Project
- Click the green **Code** button on this repository
- Select **Download ZIP**
- Extract the ZIP file to any folder on your computer
---
### 3️⃣ Install Required Dependency
Open Command Prompt inside the project folder and run: pip install PyPDF2
---
### 4️⃣ Run the Application
Inside the project folder, run: python main.py
---
### 5️⃣ Using the Application
When the program starts:
1. Choose:
   - `1` for manual text input  
   - `2` to read text from `sample.pdf`
2. The system will:
   - Convert text to Braille
   - Animate Braille pins
   - Speak each displayed letter
---
### ⚠ Requirements
- Windows OS (speech uses Windows built-in synthesizer)
- Python 3.10 or 3.11
---
## 🎯 Purpose

This project demonstrates the core working principle of a refreshable Braille display system, including character-to-Braille mapping, pin actuation logic, and assistive audio feedback.

---

## 📌 Future Improvements

- Hardware integration using ESP32
- Servo-based physical pin actuation
- Word-level synchronized speech
- Adjustable speech rate and controls

