print("Ievadi barcodus:")
barcodes = []
while True:
  barcode_line = input()
  if not barcode_line:
    break
  barcodes.append(barcode_line.strip())

colors = {}
for x in barcodes:
  if x not in colors:
    colors[x] = list(x)

kopuma = 0
barcodes_new = []

for b in barcodes:
  chars = colors[b]
  n = len(chars)
  min_len = n
  for k in range(1, n + 1):
    der = True
    for offset in range(k):
      zinamie = [
          chars[idx] for idx in range(offset, n, k) if chars[idx] != "?"
      ]
      if len(set(zinamie)) > 1:
        der = False
        break
    if der:
      min_len = k
      break
  pattern = []
  for offset in range(min_len):
    zinamie = [
        chars[idx] for idx in range(offset, n, min_len) if chars[idx] != "?"
    ]
    pattern.append(zinamie[0] if zinamie else "r")
  full_barcode = "".join(pattern[i % min_len] for i in range(n))
  barcodes_new.append(full_barcode)
  kopuma += min_len
print("Kopuma:", kopuma)

print("Ievadi barcodus")
barcodes = []
while True:
  barcode_line = input()
  if not barcode_line:
    break
  barcodes.append(barcode_line.strip())

barcode_full = "".join(barcodes)
print("Garums:", len(barcode_full))

n = len(barcode_full)
min_instrukcijas = n

for k in range(1, n + 1):
  der = True
  for offset in range(k):
    zinamie = [
        barcode_full[i] for i in range(offset, n, k) if barcode_full[i] != "?"
    ]
    if len(set(zinamie)) > 1:
      der = False
      break
  if der:
    min_instrukcijas = k
    break

print("Minimālais instrukciju skaits:", min_instrukcijas)