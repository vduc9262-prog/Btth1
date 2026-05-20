


discount = 0
sum_money = int(input('nhập tổng tiền: '))
if  sum_money >= 500000:
        discount = sum_money * 0.1 

real_money = sum_money - discount 

print(f'tổng số tiền ban đầu: {sum_money} ')
print(f'số tiền được giảm giá: {discount} ')
print(f'tổng tiền khách phải trả; {real_money}')