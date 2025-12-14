from src.decorators import handle_errors
from src.helpers import execute_and_measure_time
from src.algorithms import find_coins_greedy, find_min_coins


@handle_errors
def main():
    print("Starting algorithm comparison...")

    sums_to_compare = [128, 1699, 150034]

    for sum in sums_to_compare:
        execute_and_measure_time(find_coins_greedy, sum)
        execute_and_measure_time(find_min_coins, sum)

    print("Algorithm comparison completed.")


if __name__ == "__main__":
    main()
