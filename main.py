"""Print the grilled cheese recipe and save it when output is available."""

entry = "Spread 1 tbsp mayo on the outsides of two 12mm sourdough slices, fill with 50g sharp cheddar + 30g Gruyère, both grated, fry covered in a 150°C pan 3 min, flip for 2 min, stand on crust 1 min to vent."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
