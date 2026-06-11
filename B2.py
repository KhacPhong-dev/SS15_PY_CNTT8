atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances():
    """
    Hiển thị số dư tài khoản và số tiền trong ATM.

    Tham số:
        Không có.

    Giá trị trả về:
        Không có.
    """
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount):
    """
    Nạp tiền vào tài khoản.

    Tham số:
        amount (int): Số tiền cần nạp.

    Giá trị trả về:
        bool:
            True nếu nạp thành công.
    """
    global user_account_balance
    global atm_vault_balance

    user_account_balance += amount
    atm_vault_balance += amount

    return True


def check_withdrawal_rules(amount):
    """
    Kiểm tra các điều kiện rút tiền.

    Tham số:
        amount (int): Số tiền khách muốn rút.

    Giá trị trả về:
        tuple:
            ("INVALID_AMOUNT", fee, total_deduction)
            ("INSUFFICIENT_FUNDS", fee, total_deduction)
            ("ATM_OUT_OF_CASH", fee, total_deduction)
            ("OK", fee, total_deduction)
    """
    fee = 1100
    total_deduction = amount + fee

    if amount % 50000 != 0:
        return "INVALID_AMOUNT", fee, total_deduction

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS", fee, total_deduction

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH", fee, total_deduction

    return "OK", fee, total_deduction


def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện giao dịch rút tiền.

    Tham số:
        total_deduction (int): Tổng tiền bị trừ khỏi tài khoản.
        amount_to_dispense (int): Số tiền ATM trả cho khách.

    Giá trị trả về:
        Không có.
    """
    global user_account_balance
    global atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense


def main():
    """
    Chương trình chính điều khiển ATM.

    Tham số:
        Không có.

    Giá trị trả về:
        Không có.
    """
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")

        choice = input("Vui lòng chọn giao dịch (1-4): ")

        if choice == "1":
            display_balances()

        elif choice == "2":
            print("\n--- NẠP TIỀN ---")

            amount = input("Nhập số tiền muốn nạp: ")

            if not amount.isdigit():
                print("Vui lòng nhập số hợp lệ.")
                continue

            amount = int(amount)

            if amount <= 0:
                print("Số tiền không hợp lệ")
                continue

            if deposit_money(amount):
                print(
                    f"Giao dịch thành công! "
                    f"Số dư tài khoản hiện tại: "
                    f"{user_account_balance:,} VND."
                )

        elif choice == "3":
            print("\n--- RÚT TIỀN ---")

            amount = input("Nhập số tiền cần rút: ")

            if not amount.isdigit():
                print("Vui lòng nhập số hợp lệ.")
                continue

            amount = int(amount)

            if amount <= 0:
                print("Số tiền không hợp lệ")
                continue

            status, fee, total_deduction = check_withdrawal_rules(amount)

            if status == "INVALID_AMOUNT":
                print("Số tiền rút phải là bội số của 50,000")

            elif status == "INSUFFICIENT_FUNDS":
                print(
                    "Giao dịch thất bại: "
                    "Số dư tài khoản không đủ."
                )

            elif status == "ATM_OUT_OF_CASH":
                print(
                    "Giao dịch thất bại: "
                    "Máy ATM không đủ tiền mặt để phục vụ."
                )

            else:
                print("Giao dịch đang xử lý...")

                execute_withdrawal(
                    total_deduction,
                    amount
                )

                print(f"Phí giao dịch: {fee:,} VND")
                print(
                    f"Bạn đã rút thành công "
                    f"{amount:,} VND."
                )
                print(
                    f"Số dư tài khoản còn lại: "
                    f"{user_account_balance:,} VND."
                )

        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()