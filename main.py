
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
    """Vòng lặp xử lý menu chính."""
    book = make_book()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break

        # Chức năng 1: Tạo đơn
        if choice == "1":
            try:
                phone = input("Số điện thoại: ")
                items = input("Thuốc: ")

                order_code = add_order(book, phone, items)

                print(f"Đã tạo đơn {order_code}.")

            except EOFError:
                break

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 2: Tra cứu theo khách
        elif choice == "2":
            try:
                phone = input("Số điện thoại: ")

                print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                sub_choice = input("Chọn: ").strip()

                if sub_choice == "1":
                    codes = orders_of(book, phone)
                    print("Các đơn: " + ", ".join(codes))

                elif sub_choice == "2":
                    medicine, quantity = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {medicine} ({quantity})")

                else:
                    print("Lựa chọn không hợp lệ.")

            except EOFError:
                break

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Hủy đơn
        elif choice == "3":
            try:
                order_code = input("Mã đơn: ")

                phone = cancel_order(book, order_code)

                print(f"Đã hủy đơn của khách {phone}.")

            except EOFError:
                break

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Thoát
        elif choice == "4":
            print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
            break

        # Nhập số nhưng nằm ngoài khoảng 1-4
        elif choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        # Nhập ký tự không hợp lệ
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
