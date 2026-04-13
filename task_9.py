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


def binary_search_with_pop(m: list, x):
    m_copy = m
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

    if idx != -1:
        remove_from_list(m, x)

    return idx, m


while True:
    idx, new_m = binary_search_with_pop(new_m, x)
    if idx == -1:
        break
    else:
        count += 1
        continue
if count > 0:
    print(f"{x} ededi {count} defe tekrarlanir")
else:
    print(f"{x} ededi tapilmadi.")
