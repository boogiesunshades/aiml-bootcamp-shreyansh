"""Ten Python problems solved with loops and functional tools."""
from functools import reduce
from itertools import chain, accumulate
from operator import mul


def solve_all():
    # 1. Squares of odd numbers
    numbers = [1, 2, 3, 4, 5, 6]
    odd_squares_loop = []
    for number in numbers:
        if number % 2 == 1:
            odd_squares_loop.append(number ** 2)
    odd_squares_functional = list(map(lambda number: number ** 2,
                                      filter(lambda number: number % 2 == 1, numbers)))
    print('1. Odd squares:', odd_squares_loop, odd_squares_functional)
    # Preference: The functional pipeline is concise for filtering and transforming in sequence.

    # 2. Strip whitespace and uppercase names
    names = [' Asha ', 'Ravi  ', '  Meera']
    clean_names_loop = []
    for name in names:
        clean_names_loop.append(name.strip().upper())
    clean_names_functional = list(map(lambda name: name.strip().upper(), names))
    print('2. Clean names:', clean_names_loop, clean_names_functional)
    # Preference: map() is concise when applying the same transformation to every item.

    # 3. Pairwise products
    first_numbers, second_numbers = [2, 3, 4], [5, 6, 7]
    pairwise_products_loop = []
    for position in range(len(first_numbers)):
        pairwise_products_loop.append(first_numbers[position] * second_numbers[position])
    pairwise_products_functional = list(map(mul, first_numbers, second_numbers))
    print('3. Pairwise products:', pairwise_products_loop, pairwise_products_functional)
    # Preference: map() with mul clearly expresses pairwise multiplication.

    # 4. Words longer than four characters
    words = ['apple', 'pear', 'banana', 'kiwi', 'orange']
    long_words_loop = []
    for word in words:
        if len(word) > 4:
            long_words_loop.append(word)
    long_words_functional = list(filter(lambda word: len(word) > 4, words))
    print('4. Long words:', long_words_loop, long_words_functional)
    # Preference: filter() directly communicates a selection operation.

    # 5. Product using reduce
    factors = [2, 3, 4, 5]
    product_loop = 1
    for factor in factors:
        product_loop *= factor
    product_functional = reduce(mul, factors, 1)
    print('5. Product:', product_loop, product_functional)
    # Preference: The loop is often clearer for beginners; reduce() is useful for a fold.

    # 6. Total price
    shopping_items = [{'price': 12.5}, {'price': 7.5}, {'price': 10.0}]
    total_price_loop = 0
    for shopping_item in shopping_items:
        total_price_loop += shopping_item['price']
    total_price_functional = sum(map(lambda item: item['price'], shopping_items))
    print('6. Total price:', total_price_loop, total_price_functional)
    # Preference: sum(map(...)) is concise for numeric aggregation.

    # 7. Flatten one level
    nested_numbers = [[1, 2], [3, 4], [5]]
    flattened_numbers_loop = []
    for number_group in nested_numbers:
        for number in number_group:
            flattened_numbers_loop.append(number)
    flattened_numbers_functional = list(chain.from_iterable(nested_numbers))
    print('7. Flattened:', flattened_numbers_loop, flattened_numbers_functional)
    # Preference: chain.from_iterable() is purpose-built for flattening one level.

    # 8. Map strings to their lengths
    labels = ['cat', 'python', 'notebook']
    lengths_loop = {}
    for label in labels:
        lengths_loop[label] = len(label)
    lengths_functional = dict(map(lambda label: (label, len(label)), labels))
    print('8. Length mapping:', lengths_loop, lengths_functional)
    # Preference: A dictionary comprehension is often clearest; map() demonstrates functional style.

    # 9. Remove falsy values
    mixed_values = [0, 'hello', '', None, 12, [], [1, 2], False]
    truthy_values_loop = []
    for value in mixed_values:
        if value:
            truthy_values_loop.append(value)
    truthy_values_functional = list(filter(None, mixed_values))
    print('9. Truthy values:', truthy_values_loop, truthy_values_functional)
    # Preference: filter(None, ...) is concise when Python truthiness is the intended rule.

    # 10. Running totals
    amounts = [1, 2, 3, 4]
    running_totals_loop = []
    current_total = 0
    for amount in amounts:
        current_total += amount
        running_totals_loop.append(current_total)
    running_totals_functional = list(accumulate(amounts))
    print('10. Running totals:', running_totals_loop, running_totals_functional)
    # Preference: accumulate() is designed specifically for cumulative results.

    assert odd_squares_loop == odd_squares_functional
    assert clean_names_loop == clean_names_functional
    assert pairwise_products_loop == pairwise_products_functional
    assert long_words_loop == long_words_functional
    assert product_loop == product_functional
    assert total_price_loop == total_price_functional
    assert flattened_numbers_loop == flattened_numbers_functional
    assert lengths_loop == lengths_functional
    assert truthy_values_loop == truthy_values_functional
    assert running_totals_loop == running_totals_functional
    print('All ten loop and functional results match.')


if __name__ == '__main__':
    solve_all()
