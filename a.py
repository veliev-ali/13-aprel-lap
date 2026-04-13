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


# 1
# massiv = []
# for _ in range(5): massiv += [random.randint(0, 5)]
#
# axtarilan = float(input("Ne axtaririq: "))
#
#
# def axtar(massiv, axtarilan):
#     for i in range(5):
#         if massiv[i] == axtarilan:
#             return i
#
#         return -1
#
#
# print(massiv)
# netice = axtar(massiv, axtarilan)
# if axtarilan == -1:
#     print("Tapilmadi")
# else:
#     print(f"massiv[{netice}] = {axtarilan}")

# 2
# massiv = []
# for _ in range(5):
#     massiv += [random.randint(11, 50)]
#
#
# def sum_digits(x):
#     sum = 0
#     while x > 0:
#         sum += x % 10
#         x //= 10
#
#     return sum
#
#
# def buble_sort_by_digits_sum(m):
#     m_len = len_(m)
#     for i in range(m_len):
#         for j in range(m_len - i - 1):
#             if sum_digits(m[j]) < sum_digits(m[j + 1]):
#                 m[j], m[j + 1] = m[j + 1], m[j]
#     return m
#
#
# print(f"Initial: {massiv}")
# new_m = buble_sort_by_digits_sum(massiv)
# print(f"New: {new_m}")

# 3
# massiv = []
# print("Sozleri daxil edin")
# for i in range(1, 6):
#     massiv += [input(f"{i}. ")]
#
# new_m = buble_sort(massiv)
# print(new_m[::-1])

# 4
# massiv = []
# while True:
#     ad = input("")
#     if not ad:
#         break
#     massiv += [ad]
#
# new_m = buble_sort(massiv)
# print(new_m[::-1])

# 9
# m = []
# for _ in range(10):
#     m += [random.randint(10, 20)]
# print(f"Massiv: {m}")
#
# new_m = buble_sort(m)[::-1]
# print(f"Cesidlemedem sonra: {new_m}")
#
# x = float(input("X ededini daxil edin: "))
# count = 0
#
#
# def binary_search_with_pop(m: list, x):
#     m_copy = m
#     left = 0
#     right = len(arr) - 1
#     idx = -1
#
#     while left <= right:
#         mid = (left + right) // 2
#
#         if arr[mid] == x:
#             idx = mid
#
#         if arr[mid] < x:
#             left = mid + 1
#         else:
#             right = mid - 1
#
#     if idx != -1:
#         remove_from_list(m, x)
#
#     return idx, m
#
#
# while True:
#     idx, new_m = binary_search_with_pop(new_m, x)
#     if idx == -1:
#         break
#     else:
#         count += 1
#         continue
# if count > 0:
#     print(f"{x} ededi {count} defe tekrarlanir")
# else:
#     print(f"{x} ededi tapilmadi.")

# 10
# m = []
# for _ in range(10):
#     m += [random.randint(10, 20)]
# print(f"Massiv: {m}")
#
# new_m = buble_sort(m)[::-1]
# print(f"Cesidlemedem sonra: {new_m}")
#
# x = float(input("X ededini daxil edin: "))
# count = 0
#
#
# def binary_search_with_closest(arr, x):
#     left = 0
#     right = len(arr) - 1
#     idx = -1
#
#     while left <= right:
#         mid = (left + right) // 2
#
#         if arr[mid] == x:
#             idx = mid
#
#         if arr[mid] < x:
#             left = mid + 1
#         else:
#             right = mid - 1
#
#     closest_idx = 0
#     print(arr[left], arr[right])
#     diff_left = abs(arr[left] - x)
#     diff_right = abs(arr[right] - x)
#
#     if diff_left < diff_right:
#         closest_idx = left
#     else:
#         closest_idx = right
#
#     return idx, closest_idx
#
#
# idx, closest_idx = binary_search_with_closest(new_m, x)
# if idx != -1:
#     print(f"{x} ededi tapildi")
# else:
#     print(f"{x} ededi tapilmadi. en yaxin eded: {new_m[closest_idx]}")

# 11
# m = []
# for _ in range(10):
#     m += [random.randint(0, 2000)]
# print(f"Massiv: {m}")
#
# mid_idx = len_(m) // 2
#
# first_part = m[:mid_idx]
# last_part = m[mid_idx:]
#
# print(f"ilk yarisi: {first_part}")
# print(f"son yarisi: {last_part}")
#
#
# def count_even(num):
#     count = 0
#     while num > 0:
#         digit = num % 10
#         if digit % 2 == 0:
#             count += 1
#         num //= 10
#
#     return count
#
#
# def count_odd(num):
#     count = 0
#     while num > 0:
#         digit = num % 10
#         if digit % 2 != 0:
#             count += 1
#         num //= 10
#
#     return count
#
#
# def buble_sort_even_odd(m, even=True):
#     m_len = len_(m)
#     for i in range(m_len):
#         for j in range(m_len - i - 1):
#             if even:
#                 if count_even(m[j]) > count_even(m[j + 1]):
#                     m[j], m[j + 1] = m[j + 1], m[j]
#             else:
#                 if count_odd(m[j]) > count_odd(m[j + 1]):
#                     m[j], m[j + 1] = m[j + 1], m[j]
#
#     return m
#
#
# final_first_part = buble_sort_even_odd(first_part, False)
# final_last_part = buble_sort_even_odd(last_part, True)[::-1]
# print("Netice:", final_first_part + final_last_part)

# 12

# m = []
# for _ in range(10):
#     m += [random.randint(0, 2000)]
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
