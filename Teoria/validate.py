"""Validate the HTML file UTF-8 integrity and check fixed lines."""
with open('tp6-teoria.html', 'rb') as f:
    raw = f.read()

try:
    text = raw.decode('utf-8')
    print('File is valid UTF-8! Total chars:', len(text))
    lines = text.split('\n')
    print('Total lines:', len(lines))
    for ln in [2174, 2175, 2229, 2251, 2362, 2387]:
        line = lines[ln-1]
        ascii_safe = line[:80].encode('ascii', errors='xmlcharrefreplace').decode()
        print(f'L{ln}: {ascii_safe}')
except UnicodeDecodeError as e:
    print(f'UTF-8 error at byte {e.start}: {e}')
    print(f'Context bytes: {raw[max(0,e.start-10):e.start+10].hex()}')
