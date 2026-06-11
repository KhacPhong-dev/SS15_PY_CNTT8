available_seats = 50
flight_revenue = 0.0

BASE_PRICE = 2000.0
MAX_SEATS = 50


def calculate_ticket_cost(quantity, seat_class):
    """
    Tính tổng chi phí đặt vé.

    Parameters:
        quantity (int): Số lượng vé cần mua.
        seat_class (int): Hạng vé.
                          1 = Economy
                          2 = Business

    Returns:
        float: Tổng số tiền phải thanh toán sau khi cộng
               phí dịch vụ sân bay.
    """
    if seat_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = quantity * ticket_price
    service_fee = subtotal * 0.05

    final_total = subtotal + service_fee

    return final_total


def book_tickets(quantity, total_amount):
    """
    Xử lý đặt vé và cập nhật dữ liệu chuyến bay.

    Parameters:
        quantity (int): Số lượng vé.
        total_amount (float): Tổng tiền thanh toán.

    Returns:
        bool: True nếu đặt vé thành công.
    """
    global available_seats
    global flight_revenue

    if quantity > available_seats:
        print(
            f"Rất tiếc, chuyến bay chỉ còn "
            f"{available_seats} chỗ trống."
        )
        return False

    available_seats -= quantity
    flight_revenue += total_amount

    return True


def refund_tickets(quantity):
    """
    Xử lý hoàn vé.

    Parameters:
        quantity (int): Số lượng vé muốn hủy.

    Returns:
        float: Số tiền hoàn lại cho khách.
    """
    global available_seats
    global flight_revenue

    if available_seats + quantity > MAX_SEATS:
        return -1

    refund_amount = quantity * BASE_PRICE * 0.8

    available_seats += quantity
    flight_revenue -= refund_amount

    return refund_amount


def print_flight_report():
    """
    In báo cáo tình trạng chuyến bay VN2026.

    Báo cáo bao gồm:
    - Sức chứa tối đa.
    - Ghế đã đặt.
    - Ghế còn trống.
    - Tổng doanh thu hiện tại.
    """
    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")



while True:
    print("\n============= SKYBOOKING SYSTEM =============")
    print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
    print("1. Đặt vé máy bay")
    print("2. Hủy vé & Hoàn tiền")
    print("3. Xem tình trạng chuyến bay")
    print("4. Đóng hệ thống")
    print("=============================================")

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        print("\n--- ĐẶT VÉ MÁY BAY ---")

        quantity = input("Nhập số lượng vé: ")

        if not quantity.isdigit():
            print("Vui lòng nhập số hợp lệ.")
            continue

        quantity = int(quantity)

        if quantity <= 0:
            print("Số lượng vé phải lớn hơn 0.")
            continue

        seat_class = input(
            "Chọn hạng vé (1: Economy, 2: Business): "
        )

        if seat_class not in ["1", "2"]:
            print("Hạng vé không hợp lệ.")
            continue

        seat_class = int(seat_class)

        if quantity > available_seats:
            print(
                f"Rất tiếc, chuyến bay chỉ còn "
                f"{available_seats} chỗ trống."
            )
            continue

        total_amount = calculate_ticket_cost(quantity, seat_class)

        if seat_class == 1:
            ticket_price = BASE_PRICE
            class_name = "Economy"
        else:
            ticket_price = BASE_PRICE * 1.5
            class_name = "Business"

        subtotal = quantity * ticket_price
        service_fee = subtotal * 0.05

        if book_tickets(quantity, total_amount):
            print("\n-> Xác nhận đặt chỗ:")
            print(
                f"Số lượng: {quantity} | "
                f"Hạng: {class_name}"
            )
            print(f"Tạm tính: ${subtotal}")
            print(f"Phí dịch vụ (5%): ${service_fee}")
            print(f"Tổng thanh toán: ${total_amount}")
            print(
                f"Đặt vé thành công! "
                f"Ghế trống còn lại: {available_seats}"
            )

    elif choice == "2":
        print("\n--- HỦY VÉ & HOÀN TIỀN ---")

        quantity = input("Nhập số lượng vé muốn hủy: ")

        if not quantity.isdigit():
            print("Vui lòng nhập số hợp lệ.")
            continue

        quantity = int(quantity)

        if quantity <= 0:
            print("Số lượng vé phải lớn hơn 0.")
            continue

        refund_amount = refund_tickets(quantity)

        if refund_amount == -1:
            print(
                "Lỗi: Số lượng vé hủy vượt quá "
                "số vé đã bán ra."
            )
        else:
            print(
                f"Hủy vé thành công. "
                f"Hệ thống đã hoàn lại: "
                f"${refund_amount} "
                f"(80% giá cơ bản)."
            )
            print(
                f"Ghế trống hiện tại: "
                f"{available_seats}"
            )

    elif choice == "3":
        print_flight_report()

    elif choice == "4":
        print("Đóng hệ thống thành công!")
        break

    else:
        print("Lựa chọn không hợp lệ.")


