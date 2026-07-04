"""
Build a command-line tool that converts MB->GB and vice versa. Learns: functions, arithmetic, string formatting, f-strings, basic argparse.

- Takes number argument as starting number
- Enforces both format and type of conversion unit flags
- Returns appropriate formatted string
"""
import argparse

def main():

    # Declare parser arguments
    parser = argparse.ArgumentParser(description="Convert between MB<->GB in binary or decimal.")
    type_group = parser.add_mutually_exclusive_group()
    format_group = parser.add_mutually_exclusive_group()
    parser.add_argument("number", type=int, help="The number to be converted.")
    type_group.add_argument("-mb", "--megabytes", help="Set starting unit as MB.", action="store_true")
    type_group.add_argument("-gb", "--gigabytes", help="Set starting unit as GB.", action="store_true")
    format_group.add_argument("-d", "--decimal", help="Specifies decimal as the conversion format.", action="store_true")
    format_group.add_argument("-b", "--binary", help="Specifies binary as the conversion format.", action="store_true")

    args = parser.parse_args()
    
    if not (args.megabytes or args.gigabytes) or not (args.decimal or args.binary):
        print("Please specify whether MB or GB, and decimal or binary format. Use -h for help.")
        return

    factor = 1024 if args.binary else 1000

    if args.megabytes:
        converted = args.number / factor
        print(f"{args.number} MB = {converted} GB ({'binary' if args.binary else 'decimal'})")
    else:
        converted = args.number * factor
        print(f"{args.number} GB = {converted} MB ({'binary' if args.binary else 'decimal'})")

if __name__ == "__main__":
    main()
