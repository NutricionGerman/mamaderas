"""Inspect exact bytes on the problematic line 2593."""
with open('tp6-teoria.html', 'rb') as f:
    raw = f.read()

text = raw.decode('utf-8')
lines = text.split('\n')
line = lines[2592]  # 0-indexed, line 2593
print('Line 2593 repr:', repr(line[:120]))
print()
print('Bytes of line 2593:')
encoded = line.encode('utf-8')
for i, b in enumerate(encoded[:100]):
    print(f'{b:02x}', end=' ')
    if (i+1) % 20 == 0:
        print()
print()
