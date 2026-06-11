inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Thêm sản phẩm vào kho.

    Tham số:
        amount (int): Số lượng sản phẩm cần nhập thêm.

    Giá trị trả về:
        Không có.
    """
    global inventory_stock

    inventory_stock += amount

    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity):
    """
    Kiểm tra tồn kho trước khi bán hàng.

    Tham số:
        quantity (int): Số lượng khách muốn mua.

    Giá trị trả về:
        True nếu đủ hàng.
        False nếu không đủ hàng.
    """
    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. "
            f"Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return False

    return True


def calculate_final_price(quantity, price):
    """
    Tính tổng tiền cuối cùng của đơn hàng.

    Tham số:
        quantity (int): Số lượng mua.
        price (float): Đơn giá sản phẩm.

    Giá trị trả về:
        tuple gồm:
        - subtotal
        - discount
        - vat
        - final_total
    """
    subtotal = quantity * price

    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.10

    amount_after_discount = subtotal - discount

    vat = amount_after_discount * 0.08

    final_total = amount_after_discount + vat

    return subtotal, discount, vat, final_total


def print_report():
    """
    Hiển thị báo cáo tổng quan của cửa hàng.

    Báo cáo bao gồm:
    - Số lượng sản phẩm còn trong kho.
    - Tổng doanh thu đã ghi nhận từ các giao dịch bán hàng.
    """
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.2f}")


def main():
    global inventory_stock
    global total_revenue

    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- NHẬP HÀNG ---")

            amount = input("Nhập số lượng sản phẩm muốn thêm: ")

            if not amount.isdigit():
                print("Vui lòng nhập số hợp lệ.")
                continue

            amount = int(amount)

            if amount <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue

            add_stock(amount)

        elif choice == "2":
            print("\n--- BÁN HÀNG ---")

            quantity = input("Nhập số lượng mua: ")

            if not quantity.isdigit():
                print("Vui lòng nhập số hợp lệ.")
                continue

            quantity = int(quantity)

            if quantity <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue

            price = input("Nhập đơn giá ($): ")

            if not price.replace(".", "", 1).isdigit():
                print("Vui lòng nhập số hợp lệ.")
                continue

            price = float(price)

            if price <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue

            if not process_sale(quantity):
                continue

            subtotal, discount, vat, final_total = calculate_final_price(quantity,price)

            inventory_stock -= quantity
            total_revenue += final_total

            print("\n-> Hóa đơn chi tiết:")
            print(f"Số lượng: {quantity} | Đơn giá: ${price}")
            print(f"Tạm tính: ${subtotal}")

            if discount > 0:
                print(f"Giảm giá (10%): ${discount}")
            else:
                print("Giảm giá (10%): $0")

            print(f"Thuế VAT (8%): ${vat}")
            print(f"Tổng thanh toán: ${final_total}")
            print("Đã bán thành công!")

        elif choice == "3":
            print_report()

        elif choice == "4":
            print("Đã lưu dữ liệu. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")


main()