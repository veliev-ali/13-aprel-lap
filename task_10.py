import random
from typing import Callable


def len_(x):
    l = 0
    for _ in x:
        l += 1

    return l


def buble_sort(m):
    m_len = len_(m)
    for i in range(m_len):
        for j in range(m_len - i - 1):
            if m[j] < m[j + 1]:
                m[j], m[j + 1] = m[j + 1], m[j]
    return m


def remove_from_list(m, x):
    new_m = []
    for i in m:
        if i != x:
            new_m += [i]
            x = None  # for it to remove an element only once


m = []
for _ in range(10):
    m += [random.randint(10, 20)]
print(f"Massiv: {m}")

new_m = buble_sort(m)[::-1]
print(f"Cesidlemedem sonra: {new_m}")

x = float(input("X ededini daxil edin: "))
count = 0


def binary_search_with_closest(arr, x):
    left = 0
    right = len(arr) - 1
    idx = -1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == x:
            idx = mid

        if arr[mid] < x:
            left = mid + 1
        else:
            right = mid - 1

    closest_idx = 0
    print(arr[left], arr[right])
    diff_left = abs(arr[left] - x)
    diff_right = abs(arr[right] - x)

    if diff_left < diff_right:
        closest_idx = left
    else:
        closest_idx = right

    return idx, closest_idx


idx, closest_idx = binary_search_with_closest(new_m, x)
if idx != -1:
    print(f"{x} ededi tapildi")
else:
    print(f"{x} ededi tapilmadi. en yaxin eded: {new_m[closest_idx]}")
