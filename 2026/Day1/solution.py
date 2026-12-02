# Advent of Code 2026 - Day 1
ids = {}

with open("2026/Day1/input.txt") as f:
  for line in f:
    id = int(line)
    if id not in ids:
      ids[id] = 0
    else:
      ids[id] = ids.get(id) + 1

  # Sorted in descending order by count
  # sorted_ids = sorted(ids.items(), key=lambda item: item[1], reverse=True)

  # Sorted in ascending order by count
  sorted_ids = sorted(ids.items(), key=lambda item: item[1])

  print( sorted_ids[0][0]*sorted_ids[1][0]*sorted_ids[2][0], " is the answer")