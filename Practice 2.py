# x = 10
#
# def my_func():
#     x = 20
#     print(f"Всерeдині функції: {x}")
#
# my_func()
# print(f"Зовні функції: {x}")
# TAX_RATE = 0.20
# def calculate_price(price):
#     final_price=price*TAX_RATE+price
#     return final_price
# print(f"The price is: {calculate_price(200)}")
#
# BASE_DISCOUNT= 0.05
# def calculate_discount(price):
#     return price - price * BASE_DISCOUNT
# def calculate_vip(price):
#     vip_discount=0.2
#     return price - price * vip_discount
# print(calculate_discount(1000))
# print(calculate_vip(1000))

# raw_salaries = ["  1500", "2300 ", "  1850  ", "4000"]
# clean_sal=list(map(lambda x: int(x), raw_salaries))
# print(clean_sal)

# transfers = [50, 1500, 3200, 15, 25000, 400, 31000]
# suspicious_transfers = list(filter(lambda t: t < 100 or t>20000, transfers))
# print(suspicious_transfers)


clients = ["Олександр", "Яна", "Костянтин", "Іван", "Марія"]
sort_clients =list(sorted(clients, key=lambda c : -len(c)))
print(sort_clients)