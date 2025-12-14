from src.constants import coins


def find_min_coins(amount: int) -> dict[int, int]:
    reversed_coins = coins[::-1]

    # Для кожної суми від 0 до amount зберігаємо мінімільно необхідну кількість монет
    # і останній номінал монети, що використовувалась. Для суми, що ще не обчислювалась,
    # кількість монет встановлюємо у нескінченність.
    number_of_coins = {i: (float("inf"), 0) for i in range(amount + 1)}

    for current_sum in range(amount + 1):
        if current_sum == 0:
            number_of_coins[current_sum] = (0, 0)
            continue

        # Перебираємо всі монети, номінал яких не перевищує поточну суму. Для кожної монети
        # перераховуємо мінімальну кількість монет, необхідних для досягнення поточної суми.
        # Обираємо ту монету, яка дає мінімальну кількість монет у сумі.
        for current_coin in reversed_coins:
            if current_coin > current_sum:
                continue

            current_number_of_coins = (
                number_of_coins[current_sum - current_coin][0] + 1,
                current_coin,
            )

            if current_number_of_coins[0] < number_of_coins[current_sum][0]:
                number_of_coins[current_sum] = current_number_of_coins

    # Звертаємось до прокалькованої таблиці, щоб визначити, скільки монет кожного номіналу
    # було використано для отримання заданої суми.
    coins_used = {coin: 0 for coin in reversed_coins}
    current_amount = amount

    while current_amount > 0:
        coin_to_add = number_of_coins[current_amount][1]
        coins_used[coin_to_add] += 1
        current_amount -= coin_to_add

    return coins_used
