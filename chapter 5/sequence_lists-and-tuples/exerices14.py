nums = [1,2,3,4,7,8,24,30,29,80,77]
odds =list(filter(lambda x: x % 2 != 0, nums))
print(odds)