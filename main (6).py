# Calender
# Dan Olateju
# 04/11/25
# OCR AS Level Computer Science

import random
unsorted_list = [5, 3, 8, 4, 2, 7, 9, 1, 6, 10, 11]
searching_num = random.randint(1, 14)

def merge_sort(list):
    if len(list) <= 1:
        return list

    mid = len(list) // 2
    left = merge_sort(list[:mid])
    right = merge_sort(list[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

def binary_search(list, target):
    left = 0
    right = len(list) - 1
    print(f"{left} - {right}")

    while left <= right:
        mid = (left + right) // 2
        print(mid, f"number: {list[mid]}")
        if list[mid] == target:
            return mid
        elif list[mid] < target:
            left = mid + 1
            print(f"{left} - {right}")
        else:
            right = mid - 1
            print(f"{left} - {right}")

    return None

sorted_list = merge_sort(unsorted_list)
print(f"Sorted list: {sorted_list}")

print(f"Searching for number: {searching_num}")

binary_result = binary_search(sorted_list, searching_num)
if binary_result is not None:
    print(f"Binary Search: Number {searching_num} found at index {binary_result}")
else:
    print(f"Binary Search: Number {searching_num} not found in list")
