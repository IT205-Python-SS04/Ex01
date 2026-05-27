sum_cash = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
if sum_cash >= 500000:
    sum_sale = sum_cash * 0.1
else:
    sum_sale = 0

pay_cash = int(sum_cash - sum_sale)
print("Số tiền khách hàng phải trả là: ", pay_cash )
