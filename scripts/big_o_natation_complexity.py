import pdb
import json
import time

from bisect import bisect_left
# O(1) time, O(1) space


def measure_time(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        time_diff = end_time - start_time
        print(f"Function {func.__name__} took {time_diff} seconds")
        return result
    return wrapper


@measure_time
def first(a):
    return a[0]


# O(n) time, O(1) space
@measure_time
def contains(a, x):
    """
    Linear complexity
    :param a:
    :param x:
    :return:
    """
    for v in a:
        if v == x:
            return True
    return False


@measure_time
def contains_in_set(a, x):
    """
    O(n) time, O(n) space ==> Log complexity
    ~O(1) average per query,
    :param a:
    :param x:
    :return:
    """

    S = set(a)
    if x in S:
        return True
    return False


@measure_time
def contains_sorted(a, x):
    """
    # => constant complexity per query
    O(log n) time, O(1) space
    :param a:
    :param x:
    :return:
    """
    i = bisect_left(a, x)
    return i < len(a) and a[i] == x


def binary_search(a, x):
    """
    O(log n) time, O(1) space
    O(log n) – binary search (sorted a)
    :param a:
    :param x:
    :return:
    """
    lo, hi = 0, len(a)-1
    while lo <= hi:
        mid = (lo+hi)//2
        if a[mid] == x:
            return True
        if a[mid] < x:
            lo = mid+1
        else:
            hi = mid-1
    return False


# O(n log n) – typical comparison sort
@measure_time
def data_sorting(a):
    """
    O(n log n) time, O(n) space
    :param a:
    :return:
    """
    sorted_data = sorted(a)
    return sorted_data


# O(n²)
@measure_time
def pairs(a):
    """
    O(n^2) time, O(1) space
    :param a:
    :return:
    """
    for i in range(len(a)):
        for j in range(len(a)):
            pass

@measure_time
def has_pair_sum(a, k):
    """
    Check if there are two numbers that add up to k.
    # O(n) average time, O(n) space
    :param a:
    :param k:
    :return:
    """
    seen = set()
    for v in a:
        if k - v in seen: return True
        seen.add(v)
    return False


if __name__ == "__main__":

    choice_func = int(input("Enter the function index: "))
    power_n = int(input("Enter the power of 10 for n (e.g., 1 for 10, 2 for 100): "))
    # pdb.set_trace()
    # result = first(ls_data)
    # n=[100^[1-7]]
    n = 10**power_n
    ls_data = list(range(n))
    index = 7
    if choice_func == 1:
        res = first(ls_data)
        print(f"result => {res}")
    elif choice_func == 2:
        res = contains(ls_data, index)
        print(f"result => {res}")
    elif choice_func == 3:
        res = contains_in_set(ls_data, index)
        print(f"result => {res}")
    elif choice_func == 4:
        res = contains_sorted(ls_data, index)
        print(f"result => {res}")
    elif choice_func == 5:
        res = data_sorting(ls_data)
        print(f"result => {res}")
    elif choice_func == 6:
        res = pairs(ls_data)
        print(f"result => {res}")
    elif choice_func == 7:
        res = has_pair_sum(ls_data, index)
        print(f"result => {res}")
    elif choice_func == 8:
        res = binary_search(ls_data, index)
        print(f"result => {res}")


