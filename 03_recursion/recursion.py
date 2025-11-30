def countdown(i: int) -> None:
    print(i)
    if i <= 1:
        return
    else:
        countdown(i - 1)


# Very naive approach
def factorial(x: int) -> int:
    # Base case
    if x == 1:
        return 1
    # Recursive case
    else:
        return x * factorial(x - 1)


num = 3
countdown(num)
result_factorial = factorial(num)
print(f"{num}! is equal to {result_factorial}")
