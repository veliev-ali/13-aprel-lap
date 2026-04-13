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
m = [1001, 11100, 6514, 9, 22, 124, 350, 12]
print(f"Massiv: {m}")

mid_idx = len_(m) // 2

first_part = m[:mid_idx]
last_part = m[mid_idx:]

print(f"ilk yarisi: {first_part}")
print(f"son yarisi: {last_part}")


def count_not_zero(num):
    count = 0
    while num > 0:
        digit = num % 10
        if digit != 0:
            count += 1
        num //= 10

    return count


def sum_digits(num):
    sum = 0
    while num > 0:
        digit = num % 10
        sum += digit
        num //= 10

    return sum


def buble_sort_zero_and_sum(m, key: Callable):
    m_len = len_(m)
    for i in range(m_len):
        for j in range(m_len - i - 1):
            if key(m[j]) > key(m[j + 1]):
                m[j], m[j + 1] = m[j + 1], m[j]

    return m


final_first_part = buble_sort_zero_and_sum(first_part, count_not_zero)
final_last_part = buble_sort_zero_and_sum(last_part, sum_digits)
print("Netice:", final_first_part + final_last_part)
