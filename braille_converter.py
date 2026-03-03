# braille_converter.py

letter_map = {
    'a': 0b000001, 'b': 0b000011, 'c': 0b000101, 'd': 0b001101,
    'e': 0b001001, 'f': 0b000111, 'g': 0b001111, 'h': 0b001011,
    'i': 0b000110, 'j': 0b001110, 'k': 0b010001, 'l': 0b010011,
    'm': 0b010101, 'n': 0b011101, 'o': 0b011001, 'p': 0b010111,
    'q': 0b011111, 'r': 0b011011, 's': 0b010110, 't': 0b011110,
    'u': 0b110001, 'v': 0b110011, 'w': 0b101110, 'x': 0b110101,
    'y': 0b111101, 'z': 0b111001
}

# Numbers use a–j patterns
number_map = {str(i): letter_map[chr(ord('a') + (i-1) % 10)]
              for i in range(1, 10)}
number_map['0'] = letter_map['j']

symbol_map = {
    '.': 0b100011,
    ',': 0b000010,
    '?': 0b100101,
    '!': 0b011010,
    ';': 0b000110,
    ':': 0b100010,
    '-': 0b100100,
    '(': 0b101001,
    ')': 0b101001
}

CAPITAL_SIGN = 0b100000   # dot 6
NUMBER_SIGN = 0b001111    # dots 3-4-5-6


def pattern_to_array(pattern):
    return [(pattern >> i) & 1 for i in range(6)]


def convert_text(text):
    result = []
    number_mode = False

    for char in text:

        # SPACE
        if char == " ":
            result.append((None, ""))
            number_mode = False
            continue

        # CAPITAL LETTER
        if char.isupper():
            result.append((CAPITAL_SIGN, "CAP"))
            char = char.lower()

        # NUMBER
        if char.isdigit():
            if not number_mode:
                result.append((NUMBER_SIGN, "#"))
                number_mode = True
            result.append((number_map[char], char))
            continue
        else:
            number_mode = False

        # LETTER
        if char in letter_map:
            result.append((letter_map[char], char.upper()))

        # SYMBOL
        elif char in symbol_map:
            result.append((symbol_map[char], char))

        # UNKNOWN CHARACTER
        else:
            result.append((None, ""))

    return result
