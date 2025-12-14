from src.constants import coins


def find_coins_greedy(amount: int) -> dict[int, int]:
    coins_used = {coin: 0 for coin in coins}

    for coin in coins:
        while amount >= coin:
            coins_used[coin] += 1
            amount -= coin

    return coins_used
