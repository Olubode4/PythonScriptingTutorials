import json


def home_loan_calculator(n: int, int_rate: float, principal_: float = 1) -> float:
    r = int_rate / 12 / 100

    num = principal_ * r * (1 + r)**n
    den = (1 + r)**n - 1
    emi = num / den
    return emi


if __name__ == "__main__":

    num_of_payment = int(input(" Enter number of payments (e.g., 360 for 30 years): "))
    principal_ = 500000
    M = home_loan_calculator(n=num_of_payment, int_rate=3.98, principal_=principal_)
    total_payment = M * num_of_payment
    profit = total_payment - principal_
    res_object = {"principal": principal_, "mothly_emi": M, "total_payment": total_payment, "profit": profit}
    print(json.dumps(res_object, indent=4))
    pass