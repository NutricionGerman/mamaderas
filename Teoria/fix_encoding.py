"""Complete fix for all remaining multi-encoded chars."""

with open('tp6-teoria.html', 'rb') as f:
    raw = f.read()

print(f"File size before: {len(raw)}")

# Known bad byte sequences -> correct UTF-8
# All of these are UTF-8 chars that got double/triple/quad encoded
replacements = [
    # em-dash — (e2 80 94) double-encoded
    (bytes([0xc3, 0xa2, 0xc2, 0x80, 0xc2, 0x94]), bytes([0xe2, 0x80, 0x94])),
    # en-dash – (e2 80 93) double-encoded
    (bytes([0xc3, 0xa2, 0xc2, 0x80, 0xc2, 0x93]), bytes([0xe2, 0x80, 0x93])),
    # − minus (e2 88 92) double-encoded
    (bytes([0xc3, 0xa2, 0xc2, 0x88, 0xc2, 0x92]), bytes([0xe2, 0x88, 0x92])),
    # → arrow (e2 86 92) double-encoded
    (bytes([0xc3, 0xa2, 0xc2, 0x86, 0xc2, 0x92]), bytes([0xe2, 0x86, 0x92])),
    # ─ box-draw (e2 94 80) double-encoded
    (bytes([0xc3, 0xa2, 0xc2, 0x94, 0xc2, 0x80]), bytes([0xe2, 0x94, 0x80])),
    # ═ double-box (e2 95 90) double-encoded
    (bytes([0xc3, 0xa2, 0xc2, 0x95, 0xc2, 0x90]), bytes([0xe2, 0x95, 0x90])),
    # ≥ (e2 89 a5) double-encoded
    (bytes([0xc3, 0xa2, 0xc2, 0x89, 0xc2, 0xa5]), bytes([0xe2, 0x89, 0xa5])),
    # ó (c3 b3) double-encoded as c3 83 c2 b3
    (bytes([0xc3, 0x83, 0xc2, 0xb3]), bytes([0xc3, 0xb3])),
    # í (c3 ad) double-encoded as c3 83 c2 ad
    (bytes([0xc3, 0x83, 0xc2, 0xad]), bytes([0xc3, 0xad])),
    # é (c3 a9) double-encoded as c3 83 c2 a9
    (bytes([0xc3, 0x83, 0xc2, 0xa9]), bytes([0xc3, 0xa9])),
    # á (c3 a1) double-encoded as c3 83 c2 a1
    (bytes([0xc3, 0x83, 0xc2, 0xa1]), bytes([0xc3, 0xa1])),
    # ú (c3 ba) double-encoded as c3 83 c2 ba
    (bytes([0xc3, 0x83, 0xc2, 0xba]), bytes([0xc3, 0xba])),
    # ñ (c3 b1) double-encoded as c3 83 c2 b1
    (bytes([0xc3, 0x83, 0xc2, 0xb1]), bytes([0xc3, 0xb1])),
    # ü (c3 bc) double-encoded as c3 83 c2 bc
    (bytes([0xc3, 0x83, 0xc2, 0xbc]), bytes([0xc3, 0xbc])),
    # ° degree (c2 b0) double-encoded as c3 82 c2 b0
    (bytes([0xc3, 0x82, 0xc2, 0xb0]), bytes([0xc2, 0xb0])),
    # · middle dot (c2 b7) double-encoded as c3 82 c2 b7
    (bytes([0xc3, 0x82, 0xc2, 0xb7]), bytes([0xc2, 0xb7])),
    # ¿ (c2 bf) double-encoded as c3 82 c2 bf
    (bytes([0xc3, 0x82, 0xc2, 0xbf]), bytes([0xc2, 0xbf])),
    # ¡ (c2 a1) double-encoded as c3 82 c2 a1
    (bytes([0xc3, 0x82, 0xc2, 0xa1]), bytes([0xc2, 0xa1])),
]

total_fixed = 0
for bad, good in replacements:
    count = raw.count(bad)
    if count:
        print(f"  {count}x {bad.hex()} -> {good.hex()}")
        raw = raw.replace(bad, good)
        total_fixed += count

print(f"Total replacements: {total_fixed}")

with open('tp6-teoria.html', 'wb') as f:
    f.write(raw)

print(f"File size after: {len(raw)}")

# Validate
try:
    text = raw.decode('utf-8')
    print("Valid UTF-8!")
    lines = text.split('\n')
    # Check specific lines
    for ln, expected in [(2593, 'label:'), (2174, 'Básico'), (6, 'Teoría')]:
        line = lines[ln-1] if ln <= len(lines) else ''
        found = expected in line
        enc = line[:60].encode('ascii', errors='xmlcharrefreplace').decode()
        print(f"  L{ln} {'OK' if found else '?'}: {enc}")
except UnicodeDecodeError as e:
    print(f"UTF-8 error: {e}")
