total_bill = int(input("Nhập tổng số tiền ban đầu của hóa đơn: "))
if total_bill > 500000:
    price_solt = total_bill * 0.1
    total_bill_solt = total_bill - price_solt
else:
    total_bill_solt = total_bill

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:", price_solt)
print("Tổng tiền khác phải trả:", total_bill_solt)