from collections import Counter

# Extracts the 3 most common elements
with open("input.txt", encoding="utf-8") as f:
    numbers = (int(row.strip()) for row in f if row.strip())
    top_3 = Counter(numbers).most_common(3)


total = 1
for value, count in top_3:
    print(f"{value}: {count}")
    total *= value

print(f"Top 3 max values product: {total}")