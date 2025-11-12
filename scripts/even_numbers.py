import time


def count_even_integers_1(random_numbers: list) -> int:
    """
    Function to count even integers from a list of random numbers.
    :param random_numbers:
    :return:
    """
    # list comprehension to filter even numbers
    even_numbers = [num for num in random_numbers if num % 2 == 0]
    return len(even_numbers)


def count_even_integers_2(random_numbers: list) -> int:
    """
    Function to count even integers from a list of random numbers.
    :param random_numbers:
    :return:
    """
    # list comprehension to filter even numbers
    count = 0
    for num in random_numbers:
        if num % 2 == 0:
            count += 1
    return count


if __name__ == "__main__":
    ls_random_numbers = [num for num in range(1, 10001)] # n=[100^[1-7]

    #calculate time taken by function 1
    start_time = time.time()
    even_no_count_1 = count_even_integers_1(ls_random_numbers)
    end_time = time.time()
    print(f"Function 1 Time taken: {end_time - start_time} seconds for {even_no_count_1} even numbers")
    start_time = time.time()
    even_no_count_2 = count_even_integers_2(ls_random_numbers)
    end_time = time.time()
    print(f"Function 2 Time taken: {end_time - start_time} seconds for {even_no_count_2} even numbers")


