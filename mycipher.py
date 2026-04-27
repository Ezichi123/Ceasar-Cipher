
import sys

key = int(sys.argv[1])
result = ""

for line in sys.stdin:
    text = line.upper()

    for char in text:
        if 'A' <= char <= 'Z':
            shifted = ord(char) + key

            if shifted > ord('Z'):
                shifted -= 26

            result += chr(shifted)

for i in range(0, len(result), 5):
    block = result[i:i+5]
    print(block, end=" ")

    if (i // 5 + 1) % 10 == 0:
        print()

print()
