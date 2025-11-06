# Step 1: Define the Morse Code dictionary

MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.',
    ',': '--..--', '.': '.-.-.-', '?': '..--..', "'": '.----.',
    '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-',
    '&': '.-...', ':': '---...', ';': '-.-.-.', '=': '-...-',
    '+': '.-.-.', '-': '-....-', '_': '..--.-', '"': '.-..-.',
    '$': '...-..-', '@': '.--.-.', ' ': '/'
}

def text_to_morse(text):
    morse_text = []
    for char in text.upper():
        if char in MORSE_CODE_DICT:
            morse_text.append(MORSE_CODE_DICT[char])
        else:
            morse_text.append('?')
    return ' '.join(morse_text)

def main():
    print("Text to Morse Code Converter")
    print("Type 'exit' to quit the programme.")
    while True:
        user_input = input("\nEnter text to convert: ")
        if user_input == 'exit':
            print("Closing...")
            break
        morse = text_to_morse(user_input)
        print(f'Morse Code: \n{morse}')

if __name__ == "__main__":
    main()   