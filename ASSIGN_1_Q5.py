def base_conversions(num):
    # Convert decimal number into binary, octal, and hexadecimal
    binary = bin(num)[2:]        # remove '0b' prefix
    octal = oct(num)[2:]         # remove '0o' prefix
    hexa = hex(num)[2:].upper()  # remove '0x' prefix and convert to uppercase

    # Display converted values and their digit counts
    print(f"Binary: {binary} (Digits: {len(binary)})")
    print(f"Octal: {octal} (Digits: {len(octal)})")
    print(f"Hexadecimal: {hexa} (Digits: {len(hexa)})")

    # Reverse the conversions — convert back to decimal
    decimal_from_binary = int(binary, 2)
    decimal_from_octal = int(octal, 8)
    decimal_from_hexa = int(hexa, 16)

    # Display results to verify correctness
    print("\nReversed Conversions (Back to Decimal):")
    print(f"From Binary: {decimal_from_binary}")
    print(f"From Octal: {decimal_from_octal}")
    print(f"From Hexadecimal: {decimal_from_hexa}")


def main():
    try:
        num = int(input("Enter a decimal number: "))
        if num < 0:
            print("Please enter a non-negative integer.")
        else:
            base_conversions(num)
    except ValueError:
        print("Invalid input! Please enter a valid integer.")


if __name__ == "__main__":
    main()