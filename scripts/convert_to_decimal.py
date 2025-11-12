import pdb


def main(str_binary: str, *arg) -> int:
    """
    The main function to convert binary string to decimal integer.
    :param str_binary:
    :param arg:
    :return:
    """

    return convert_to_decimal(str_binary)


def convert_to_decimal(value_: str) -> int:
    """
    The function to convert binary string to decimal integer.
    :param value_:
    :return:
    """
    conversion: int = 1
    result: int = 0
    for indx in range(len(value_) - 1, -1, -1):
        if value_[indx] == "1":
            result += conversion
        conversion *= 2
    return result


def validate_input_debug(value_: str) -> None:
    """
    Debug version of input validation.
    :param value_:
    :return:
    """
    elem_gt_2 = list(map(lambda x: int(x) > 1, str_binary))
    pdb.set_trace()
    if any(elem_gt_2):
        raise ValueError("Input binary number is invalid.")


def validate_input(value_: str) -> None:
    """
    The function to validate input binary string.
    :param value_:
    :return:
    """
    for char in value_:
        if char not in ['0', '1']:
            raise ValueError("Input binary number is invalid.")


if __name__ == "__main__":

    str_binary: str = input("Enter a binary number: ")
    try:
        validate_input(str_binary)
    except ValueError as ve:
        print(f"The input string value {str_binary} resulted in error => {ve}")
        exit(1)
    int_value = main(str_binary)
    print(f"Binary value: {str_binary} to Decimal value: {int_value}")