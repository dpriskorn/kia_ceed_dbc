import zlib
import sys

if len(sys.argv) != 2:
    print("Usage: python extract_ref.py <input_file>")
    sys.exit(1)

data = open(sys.argv[1], "rb").read()

positions = []
p = 0

while True:
    p = data.find(b"\x78\xda", p)
    if p == -1:
        break
    positions.append(p)
    p += 2

print("Found", len(positions), "streams")

for i, pos in enumerate(positions):
    print("\nStream", i, "at", hex(pos))

    d = zlib.decompressobj()

    try:
        out = d.decompress(data[pos:])

        print("Output length:", len(out))

        with open(f"source/stream_{i}.bin", "wb") as f:
            f.write(out)

    except Exception as e:
        print("ERROR:", e)
