import sys

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
            'v', 'w', 'x', 'y', 'z', '~', '!', '@', '#', '$', '%', '^', '&', '*', '-', '_', '`']


def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""
    if encode_or_decode == "decode":
        shift_amount *= -1
    for letter in original_text:

        if letter not in alphabet:
            output_text += letter
        else:
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]
    print(f"Here is the {encode_or_decode}d result: {output_text}")


#   python3 caesar.py encode 'ssh -i private.key user@school21.ru' 12
def main():
    if len(sys.argv) != 4:
        raise Exception("Usage: python3 caesar.py <encode|decode> <text> <shift>")

    for letters in sys.argv[2]:
       if letters not in alphabet:
           raise Exception("The script does not support your language yet")

    if not sys.argv[3].lstrip('-').isdigit():
        raise SystemExit("Shift must be an integer")

    caesar(original_text = sys.argv[2], shift_amount = int(sys.argv[3]), encode_or_decode = sys.argv[1])


if __name__ == '__main__':
    main()
