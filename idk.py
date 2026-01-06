from collections import Counter

my_list = [1, 2, 2, 3, 4, 4, 5, 1]
counts = Counter(my_list)
single_occurrence_elements = [item for item, count in counts.items() if count == 1]
# print(single_occurrence_elements)
print(counts)