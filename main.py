"""
0–25  → A–Z
26–51 → a–z
52–61 → 0–9
62    → +
63    → /
"""
BASE64_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def encode_base64(input_string):
    # Get the unicode binary value for each char of the string & apply UTF-8 Padding
    full_binary_string = ''.join([format(ord(c), '08b') for c in input_string])

    padded_bits = 0

    # Check if padding is needed
    if len(full_binary_string) % 6 != 0:
        # Calculate how many bits are needed to make the length a multiple of 6
        padded_bits = (6 - (len(full_binary_string) % 6)) % 6

        full_binary_string += '0' * padded_bits

    # Get the 6-bit chunks from the binary string
    six_bit_chunks = [full_binary_string[i:i+6] for i in range(0, len(full_binary_string), 6)]

    # Get decimal from binary
    base_64_codes = [int(six_bit_chunks, 2) for six_bit_chunks in six_bit_chunks]

    # Map decimal to Base64 chars
    base_64_chars = [BASE64_CHARS[code] for code in base_64_codes]

    return ''.join(base_64_chars) + '=' * (padded_bits // 2)


def decode_base64(base_64_string):
    # First we check the padding
    padding_count = base_64_string.count('=')

    # Remove padding for processing
    base_64_string = base_64_string.rstrip('=')

    # Convert each Base64 char to its corresponding 6-bit binary string
    # We are converting to 6 bits because some values may map to less than 6 bits,
    # eg: 1 -> 1 which is '1' in binary, but we need '000001'
    full_binary_string = ''.join([format(BASE64_CHARS.index(c), '06b') for c in base_64_string])

    # Remove the padded bits added during encoding
    if padding_count:
        full_binary_string = full_binary_string[:-padding_count * 2]

    # Get the 8-bit chunks from the binary string
    eight_bit_chunks = [full_binary_string[i:i+8] for i in range(0, len(full_binary_string), 8)]

    # Get decimal from binary
    unicode_codes = [int(eight_bit_chunks, 2) for eight_bit_chunks in eight_bit_chunks]

    # Map decimal to chars
    decoded_chars = [chr(code) for code in unicode_codes]

    return ''.join(decoded_chars)


if __name__ == "__main__":
    test_string = "Hello, World!"
    encoded = encode_base64(test_string)
    print(f"Encoded: {encoded}")

    decoded = decode_base64(encoded)
    print(f"Decoded: {decoded}")
