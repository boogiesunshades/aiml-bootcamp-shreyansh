"""Utility functions for basic arithmetic and prime number checks."""


def average(nums: list[int]) -> float:
    """Return the arithmetic mean of a list of integers.

    Args:
        nums: A list of integers to average.

    Returns:
        The arithmetic mean as a float, or 0.0 if the list is empty.
    """
    if not nums:
        return 0.0
    return sum(nums) / len(nums)


def biggest(nums: list[int]) -> int | None:
    """Return the largest integer in a list.

    Args:
        nums: A list of integers to inspect.

    Returns:
        The maximum integer in the list, or None if the list is empty.
    """
    if not nums:
        return None
    largest = nums[0]
    for number in nums[1:]:
        largest = max(largest, number)
    return largest


def is_prime(n: int) -> bool:
    """Return whether an integer is a prime number.

    Integers less than or equal to 1 are not prime.

    Args:
        n: The integer to test for primality.

    Returns:
        True if n is prime, False otherwise.
    """
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True
