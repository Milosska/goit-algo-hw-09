import timeit
from typing import Callable


def execute_and_measure_time(algorithm_func: Callable, amount: int) -> None:
    result = algorithm_func(amount)
    measured_func = timeit.timeit(stmt=lambda: algorithm_func(amount), number=1)

    print(f"Greedy algorithm calculated coins for {amount}: {result}")
    print(f"Execution time: {measured_func}")
