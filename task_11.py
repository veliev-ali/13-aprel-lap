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
    m += [random.randint(0, 2000)]
print(f"Massiv: {m}")

mid_idx = len_(m) // 2

first_part = m[:mid_idx]
last_part = m[mid_idx:]

print(f"ilk yarisi: {first_part}")
print(f"son yarisi: {last_part}")


def count_even(num):
    count = 0
    while num > 0:
        digit = num % 10
        if digit % 2 == 0:
            count += 1
        num //= 10

    return count


def count_odd(num):
    count = 0
    while num > 0:
        digit = num % 10
        if digit % 2 != 0:
            count += 1
        num //= 10

    return count


def buble_sort_even_odd(m, even=True):
    m_len = len_(m)
    for i in range(m_len):
        for j in range(m_len - i - 1):
            if even:
                if count_even(m[j]) > count_even(m[j + 1]):
                    m[j], m[j + 1] = m[j + 1], m[j]
            else:
                if count_odd(m[j]) > count_odd(m[j + 1]):
                    m[j], m[j + 1] = m[j + 1], m[j]

    return m


final_first_part = buble_sort_even_odd(first_part, False)
final_last_part = buble_sort_even_odd(last_part, True)[::-1]
print("Netice:", final_first_part + final_last_part)
