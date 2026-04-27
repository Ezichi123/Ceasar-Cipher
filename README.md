# Caesar Cipher (CLI)

This project implements a simple Caesar Cipher using the command line (CLI).  
It reads input text, removes non-letter characters, converts to uppercase, and shifts each letter by a given key.

## Features
- Accepts shift value as a command-line argument
- Reads input from standard input (stdin)
- Filters out non-alphabet characters
- Outputs encrypted text in:
  - Blocks of 5 letters
  - 10 blocks per line

## Usage

```bash
python3 mycipher.py <key> < inputfile

