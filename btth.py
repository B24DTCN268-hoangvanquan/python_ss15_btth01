inventory_stock = 100
total_revenue = 0.0

def add_stock():
    global inventory_stock
    print("\n--- NHẬP HÀNG ---")
    amount = input("Nhập số lượng sản phẩm muốn thêm: ")
    if not amount.isdigit():
        print("Vui lòng nhập số.")
        return
    amount = int(amount)
    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def calculate_final_price(quantity, price):
    subtotal = quantity * price
    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.1
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat
    return final_total, subtotal, discount, vat

def process_sale():
    global inventory_stock
    global total_revenue
    print("\n--- BÁN HÀNG ---")
    quantity = input("Nhập số lượng mua: ")
    price = input("Nhập đơn giá ($): ")

    if not quantity.isdigit():
        print("Vui lòng nhập số.")
        return
    if not price.replace(".", "", 1).isdigit():
        print("Vui lòng nhập số.")
        return
    quantity = int(quantity)
    price = float(price)
    if quantity <= 0 or price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return
    final_total, subtotal, discount, vat = calculate_final_price(quantity, price)
    inventory_stock -= quantity
    total_revenue += final_total
    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")

    if discount > 0:
        print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")
    print("Đã bán thành công!")

def print_report():
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")


while True:
    choice = int(input("""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4): """))

    match choice:
        case 1:
            add_stock()
        case 2:
            process_sale()
        case 3:
            print_report()
        case 4:
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")