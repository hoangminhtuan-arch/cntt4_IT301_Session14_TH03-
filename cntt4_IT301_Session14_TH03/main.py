
"""Chương trình menu đơn thuốc An Khang."""

from don_thuoc import (
    make_book,
    add_order,
    orders_of,
    top_medicine,
    cancel_order
)


def show_menu():
    """In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Chạy chương trình menu."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        # 1. Tạo đơn
        if choice == "1":
            phone = input("Số điện thoại: ")
            items = input("Thuốc: ")

            try:
                code = add_order(book, phone, items)
                print(f"Đã tạo đơn {code}.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # 2. Tra cứu theo khách
        elif choice == "2":
            phone = input("Số điện thoại: ")

            print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
            sub_choice = input("Chọn: ").strip()

            try:
                if sub_choice == "1":
                    codes = orders_of(book, phone)
                    print("Các đơn: " + ", ".join(codes))

                elif sub_choice == "2":
                    medicine, quantity = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {medicine} ({quantity})")

                else:
                    print("Lựa chọn không hợp lệ.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # 3. Hủy đơn
        elif choice == "3":
            code = input("Mã đơn: ")

            try:
                phone = cancel_order(book, code)
                print(f"Đã hủy đơn của khách {phone}.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # 4. Thoát
        elif choice == "4":
            print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
            break

        # Nhập sai menu chính
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
