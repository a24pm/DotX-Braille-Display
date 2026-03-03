import subprocess


def speak(text):
    if not text.strip():
        return

    # Escape single quotes
    text = text.replace("'", "''")

    command = f'''
    Add-Type -AssemblyName System.Speech;
    $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer;
    $speak.Speak('{text}');
    '''

    subprocess.run(
        ["powershell", "-Command", command],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
