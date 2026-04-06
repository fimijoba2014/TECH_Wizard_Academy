p = 1000
r = 0.07

amount_10 = p *(1+r) **10
amount_20 = p *(1+r) **20
amount_30 = p *(1+r) **30


print("Investment Growth at 7% Annual Return")
print("--------------------------------------")
print(f"After 10 years: ${amount_10:.2f}")
print(f"After 20 years: ${amount_20:.2f}")
print(f"After 30 years: ${amount_30:.2f}")