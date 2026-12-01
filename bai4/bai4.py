def discounted_price(price, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    discounted = price * (100 - percent) // 100
    discounted = (discounted // 1000) * 1000

    return max(1000, discounted)


def apply_discount_in_place(prices, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)


def discounted_copy(prices, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    result = []

    for price in prices:
        result.append(discounted_price(price, percent))

    return result


def total_after_discount(prices, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    total = 0

    for price in prices:
        total += discounted_price(price, percent)

    return total