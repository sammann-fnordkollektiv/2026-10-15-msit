_1_EUR_N_USD = 1.10

def format_(currency: str, amount: float, rate: float) -> str:
    converted = amount * rate
    # Given 'round(...)' does not do "2 Nachkommastellen"
    formatted = round(converted, 2)
    # Force two decimal places
    two_decimal_places = f"{formatted:.2f}"
    return f"{currency}{two_decimal_places}"


# Your code here
def convert(currency_amount:str) -> str:
    currency = currency_amount[0]
    amount = float(currency_amount[1:])
    converted = 0
    if currency == "$":
        return format_("€", amount, 1 / _1_EUR_N_USD)
    if currency == "€":
        return format_("$", amount, _1_EUR_N_USD)

expect = "€100.00"
actual = convert("$110")
assert actual == expect

expect = "$55.00"
actual = convert("€50")
assert actual == expect


expect = "$88.00"
actual = convert("€80")
assert actual == expect

expect = "€50.00"
actual = convert("$55.0")
print(actual)
assert actual == expect