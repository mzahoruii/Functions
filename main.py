# def calculate_expr(x):
#     result = x**2 +2
#     return result
# a=calculate_expr(3)
# print(a)

#Live coding 1
# def calculate_profit(rev, costs ):
#     if fixed_costs>rev:
#         return rev-costs
#     return (rev-costs)-(rev-costs)*0,18
# revenue = 500000
# fixed_costs = 350000
#
#  net_profit = calculate_profit(revenue, fixed_costs)
#
# def calculate_clients_revenue(income, debt):
#     if income<=0:
#         return "Відмовлено: некоректний дохід"
#     navantazhennia = (debt/income)*100
#     if navantazhennia>40:
#         return "Відмовлено: високе кредитне навантаження"
#     else:
#         return "Схвалено"
# income = 40000
# debt = 18000
# print(calculate_clients_revenue(income, debt))
#
# def conventer (amount, r, fee_percent: int=0):
#     total_sum=amount * r
#     fee=total_sum * fee_percent
#     return total_sum - fee
# sum=1000
# rate=45
# print(f"Your money is {conventer(sum,rate, 0.03)}")

# def bonus_calculator(sales , rate, grant_bonus=1500):
#     bonus = sales * rate
#     if bonus< grant_bonus:
#         return grant_bonus
# print(f"Manager 1: Your bonus is {bonus_calculator(50000, 0, 15000)}")
# print(f"Manager 2: Your bonus is {bonus_calculator( 10000,0, 3000)}")
