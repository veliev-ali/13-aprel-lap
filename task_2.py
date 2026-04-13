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
for _ in range(5):
    massiv += [random.randint(11, 50)]


def sum_digits(x):
    sum = 0
    while x > 0:
        sum += x % 10
        x //= 10

    return sum


def buble_sort_by_digits_sum(m):
    m_len = len_(m)
    for i in range(m_len):
        for j in range(m_len - i - 1):
            if sum_digits(m[j]) < sum_digits(m[j + 1]):
                m[j], m[j + 1] = m[j + 1], m[j]
    return m


print(f"Initial: {massiv}")
new_m = buble_sort_by_digits_sum(massiv)
print(f"New: {new_m}")
