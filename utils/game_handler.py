
# Morse code dictionary
MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', ' ': ' ', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '0': '-----', '.': '.-.-.-', ',': '--..--', '?': '..--..',
    '!': '-.-.--', '@': '.--.-.'
}

def validate_input(text):
    try:
        # Check if input is empty
        if not text.strip():
            raise ValueError("Input cannot be empty")
        
        # Check if input contains only valid characters
        valid_chars = set(MORSE_CODE.keys())
        if not all(char.upper() in valid_chars for char in text):
            raise ValueError("Input contains invalid characters. Only letters, numbers, and basic punctuation are allowed.")
        
        return text
    except Exception as e:
        raise ValueError(str(e))

def convert_to_morse(text):
    try:
        # Convert text to uppercase and convert each character to Morse code
        morse_text = ' '.join(MORSE_CODE[char.upper()] for char in text)
        return morse_text
    except Exception as e:
        raise ValueError(str(e))