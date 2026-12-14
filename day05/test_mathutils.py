"""Unit tests for the mathutils module."""

from mathutils import average, biggest, is_prime


def test_average_normal_cases() -> None:
    """Verify average on typical non-empty integer lists."""
    assert average([10, 20, 30]) == 20.0
    assert average([-5, 5]) == 0.0
    assert average([1, 2]) == 1.5


def test_average_edge_cases() -> None:
    """Verify average on empty, single-element, and zero lists."""
    assert average([]) == 0.0
    assert average([42]) == 42.0
    assert average([0, 0, 0]) == 0.0


def test_biggest_normal_cases() -> None:
    """Verify biggest on positive and negative integer lists."""
    assert biggest([3, 17, 9, 4]) == 17
    assert biggest([-10, -3, -50]) == -3


def test_biggest_edge_cases() -> None:
    """Verify biggest on empty, single-element, and zero lists."""
    assert biggest([]) is None
    assert biggest([7]) == 7
    assert biggest([0]) == 0


def test_is_prime_primes() -> None:
    """Verify is_prime returns True for known prime numbers."""
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(13) is True
    assert is_prime(97) is True


def test_is_prime_non_primes_and_edge_cases() -> None:
    """Verify is_prime returns False for 0, 1, negatives, and composites."""
    assert is_prime(-7) is False
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(4) is False
    assert is_prime(9) is False
    assert is_prime(100) is False
