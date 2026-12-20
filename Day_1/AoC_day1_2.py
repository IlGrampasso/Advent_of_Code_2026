from collections import Counter

# Extracts the 3 least common elements
with open("input.txt", encoding="utf-8") as f:
    numbers = (int(row.strip()) for row in f if row.strip())
    stats = Counter(numbers)

top_3 = stats.most_common()[:-4:-1]


total = 1
for value, count in top_3:
    print(f"{value}: {count}")
    total *= value

print(f"Top 3 min values product: {total}")