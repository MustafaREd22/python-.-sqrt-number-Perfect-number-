import math


def is_perfect_square(n):
    """Check if a number is a perfect square using sqrt."""
    if n < 0:
        return False
    sqrt_n = int(math.sqrt(n))
    return sqrt_n * sqrt_n == n


def is_perfect_number(n):
    """Check if a number is a perfect number.

    A perfect number equals the sum of its proper divisors.
    For example, 6 = 1 + 2 + 3.
    """
    if n <= 1:
        return False
    divisor_sum = 1
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            divisor_sum += i
            if i != n // i:
                divisor_sum += n // i
    return divisor_sum == n


def find_perfect_numbers(limit):
    """Find all perfect numbers up to the given limit."""
    return [n for n in range(2, limit + 1) if is_perfect_number(n)]


def main():
    print("=== Perfect Square Checker ===")
    for num in [0, 1, 4, 9, 15, 16, 25, 26]:
        result = "is" if is_perfect_square(num) else "is not"
        print(f"  {num} {result} a perfect square (sqrt = {math.sqrt(num):.4f})")

    print("\n=== Perfect Number Checker ===")
    limit = 10000
    perfect_nums = find_perfect_numbers(limit)
    print(f"  Perfect numbers up to {limit}: {perfect_nums}")

    for num in perfect_nums:
        divisors = [i for i in range(1, num) if num % i == 0]
        print(f"  {num} = {' + '.join(map(str, divisors))} = {sum(divisors)}")


if __name__ == "__main__":
    main()
