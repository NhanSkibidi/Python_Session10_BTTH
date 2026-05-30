cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True: 
    print(""" 
=========================================================
    SHOPEE CART MANAGEMENT SYSTEM
=========================================================
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
    """)
    choose = input("Nhập lựa chọn: ")

    if not choose.isdigit():
        print("Lỗi: Vui lòng nhập số từ 1-5")
        continue
    choose = int(choose)
    match choose:
        case 1:
            money = 0
            total_qty = 0
            print("--- Chi Tiết Sản Phẩm ---")
            print("STT | Mã | Tên Sản Phẩm | Số Lượng | Đơn Giá | Thành Tiền")
            for i, item in enumerate(cart_items, start=1):
                code, name, qty, price = item
                total = price * qty
                money += total
                total_qty += qty
                print(f"{i} | {code} | {name} | {qty} | {price:,}đ | {total:,}đ")
            print(f"Tổng số sản phẩm trong giỏ: {total_qty}")
            print(f"Tổng số tiền: {money:,}đ")

        case 2:
            code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            try:
                qty = int(input("Nhập số lượng: "))
                price = int(input("Nhập đơn giá: "))
            except ValueError:
                print("Lỗi: Số lượng và đơn giá phải là số nguyên")
                continue

            if qty <= 0 or price < 0:
                print("Lỗi: Số lượng phải >0 và đơn giá >=0")
                continue
            for item in cart_items:
                if item[0] == code:
                    item[2] += qty
                    print("Đã cập nhật số lượng sản phẩm.")
                    break
            else:
                cart_items.append([code, name, qty, price])
                print("Đã thêm sản phẩm mới.")

        case 3:
            code = input("Nhập mã sản phẩm cần cập nhật: ")
            try:
                new_qty = int(input("Nhập số lượng mới: "))
            except ValueError:
                print("Lỗi: Số lượng phải là số nguyên")
                continue

            if new_qty <= 0:
                print("Lỗi: Số lượng phải >0")
                continue

            for item in cart_items:
                if item[0] == code:
                    item[2] = new_qty
                    print("Đã cập nhật số lượng sản phẩm.")
                    break
            else:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case 4:
            code = input("Nhập mã sản phẩm cần xóa: ")
            for item in cart_items:
                if item[0] == code:
                    cart_items.remove(item)
                    print("Đã xóa sản phẩm khỏi giỏ hàng.")
                    break
            else:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case 5:
            print("Thoát chương trình...")
            break
        case _:
            print("Lỗi: Vui lòng nhập số từ 1-5")
