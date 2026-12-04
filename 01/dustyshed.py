from collections import Counter

with open("input.txt", "r") as file:
    IDs = [int(line.strip()) for line in file]

# print(IDs)

def top_3_ids(IDs):
    occurence_count = Counter(IDs)
    n = 0
    while n < 3:
        n += 1
        return occurence_count.most_common(3)
first = top_3_ids(IDs)[0][0]
print(first)

# top_3_values = list(map(lambda i: i[0], filter(lambda i: i[1] in top_3_ids(IDs), top_3_ids(IDs))))
# print(top_3_values)
# class Pair:
#     def __init__(self, first, second):
#         self.first = first
#         self.second = second

# def top3IDs(arr, n):
#     if ()