from chunkers import labels

SPANS = [(0, 300), (300, 2800), (2800, 3500)]
CHUNKS = [(0, 1000), (1000, 2000), (2000, 3000), (3000, 3500)]

for n, (start, end) in enumerate(CHUNKS):
    print(f"c{n} [{start}, {end}] -> {labels(start, end, SPANS)}")

print("yours:", labels(1000, 2000, [(0, 1800), (1800, 2100), (2100, 3000)]))
print("edge:", labels(0, 1000, [(500, 1500)]))
