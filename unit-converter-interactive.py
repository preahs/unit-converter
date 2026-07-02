"""
Build a command-line tool that converts MB->GB and vice versa. Learns: functions, arithmetic, string formatting, f-strings, basic argparse.

- Ask if user prefers decimal or binary format
- Ask if input will be MB or GB
- Ask for user input to obtain MB/GB number
- Returns it converted to opposite unit
- Basic error handling for incorrect input
"""

def main():
    while True:
        try:
            dec_or_binary = input("Decimal or binary (enter d or b)?: ")
            if dec_or_binary.lower() != "d" and dec_or_binary.lower() != "b":
                print("Input must be either 'd' or 'b'")
                continue
        except ValueError:
            print("Invalid value entered.")
            continue
        else:
            break
    while True:
        try:
            unit_type = input("Enter starting unit (MB or GB): ")
            if unit_type.upper() != "MB" and unit_type.upper() != "GB":
                print("Input must be either 'MB' or 'GB' (case insensitive)")
                continue
        except ValueError:
                print("Invalid value entered.")
                continue
        else:
            break
    while True:
        try:
            number = int(input("Enter number you wish to convert: "))
        except ValueError:
                print("Invalid value entered.")
                continue
        else:
            break

    if dec_or_binary.lower() == "b":
        if unit_type.upper() == "MB":
            converted_number = number / 1024
            print(f"{number} MB = {converted_number} GB (binary)")
        elif unit_type.upper() == "GB":
            converted_number = number * 1024
            print(f"{number} GB = {converted_number} MB (binary)")
    elif dec_or_binary.lower() == "d":
        if unit_type.upper() == "MB":
            converted_number = number / 1000
            print(f"{number} MB = {converted_number} GB (decimal)")
        elif unit_type.upper() == "GB":
            converted_number = number * 1000
            print(f"{number} GB = {converted_number} MB (decimal)")
 
if __name__ == "__main__":
    main()
