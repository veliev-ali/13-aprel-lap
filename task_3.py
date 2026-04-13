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


massiv = []
print("Sozleri daxil edin")
for i in range(1, 6):
    massiv += [input(f"{i}. ")]

new_m = buble_sort(massiv)
print(new_m[::-1])
