"""
Build a command-line tool that converts MB->GB and vice versa. Learns: functions, arithmetic, string formatting, f-strings, basic argparse.

- Ask if user prefers decimal or binary format
- Ask if input will be MB or GB
- Ask for user input to obtain MB/GB number
- Returns it converted to opposite unit
- Basic error handling for incorrect input
"""
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("number")

if __name__ == "__main__":
    main()
