# bài 1
# Dataset orders:
orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]

# 1
flag_is_suspicious = False
sum = 0
count = 0
order_more_than_15m = None
max_order = orders[0]
min_order = orders[0]
for order in orders:
    sum += order["price"]
    if order["price"] >= 15000000:
        count += 1

    if order["price"] > 50000000:
        flag_is_suspicious = True
        order_more_than_15m = order
    if order["price"] > max_order["price"]:
        max_order = order

    if order["price"] < min_order["price"]:
        min_order = order

print(f"""
Tong doanh thu: {sum} VND
So don hang VIP (>= 15tr): {count} don
Don hang gia tri CAO NHAT: {max_order["id"]} - {max_order["name"]} ({max_order["price"]} VND)
Don hang gia tri THAP NHAT: {min_order["id"]} - {min_order["name"]} ({min_order["price"]} VND)
CANH BAO RUI RO: Phat hien don {order_more_than_15m['id']} - {order_more_than_15m['name']} co gia tri {order_more_than_15m['price']} VND > 50tr!
KET LUAN CAM CO: Co is_suspicious = {flag_is_suspicious}

""")


# bài 2
students = [
    {"id": "SV01", "name": " Nguyen Van An ", "email": " an.nguyen@rikkei.edu.vn ", "phone": " 0987654321 "},
    {"id": "SV02", "name": " Tran Thi Bich ", "email": " bich_gmail.com ", "phone": " 0912345678 "},
    {"id": "SV03", "name": " Le Hoang Cuong ", "email": " cuong@gmail.com ", "phone": " 09876abcde "},
    {"id": "SV04", "name": " Pham Minh Dung ", "email": " dung@gmail.com ", "phone": " 0355667788 "}
]

def check_email(email):
    if email.count("@") != 1:
        return "KHONG HOP LE (Thieu @)"
    if not (email.endswith(".com")) or (email.endswith(".edu.vn")):
        return "KHONG HOP LE (email sai duoi)"
    return None

def check_phone(phone):
    if  len(phone) != 10:
        return "KHONG HOP LE (Do dai SDT khong hop le)"
    if not phone.isdigit():
        return "KHONG HOP LE (SDT chua chu)"
    if phone[0] != "0":
        return "KHONG HOP LE (SDT phai bat dau bang '0')"
    return None

result_email= None
result_phone = None

for student in students:
    clean_name = student["name"].strip()
    clean_email = student["email"].strip()
    clean_phone = student["phone"].strip()

    result_email = check_email(clean_email)
    result_phone = check_phone(clean_phone)

    print(f"""[{student["id"]}] {clean_name} | Email: {clean_email} | SDT: {clean_phone} -> {result_email or result_phone or "HO SO HOP LE"}""")
