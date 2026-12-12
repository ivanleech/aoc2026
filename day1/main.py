from collections import Counter

# url = "https://adventofcode.com/2026/day/1/input"
# data = requests.get(url).text.strip()
# items = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

# ingest input.txt
with open("input.txt", "r") as f:
    data = f.read().strip()

nums = data.splitlines()

counter = Counter(nums)
freq = []
for num, count in counter.items():
    freq.append((count, num))

freq.sort()

top3 = freq[-3:]
top3_mult = 1
for count, num in top3:
    top3_mult *= int(num)
print(f"{top3_mult=}")

btm3 = freq[:3]
btm3_mult = 1
for count, num in btm3:
    btm3_mult *= int(num)
print(f"{btm3_mult=}")
