
"""Chương trình menu dòng lệnh đơn thuốc An Khang.
Chạy: python main.py
"""

from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Vòng lặp menu chính."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                items = input("Thuốc: ")

                order_id = add_order(book, phone, items)
                print(f"Tạo đơn thành công: {order_id}")

            elif choice == "2":
                phone = input("Số điện thoại: ")

                sub_choice = input(
                    "1. Danh sách đơn  2. Thuốc mua nhiều nhất\nChọn: "
                ).strip()

                if sub_choice == "1":
                    order_ids = orders_of(book, phone)
                    print("Các đơn:", ", ".join(order_ids))

                elif sub_choice == "2":
                    code, quantity = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {code} ({quantity})")

                else:
                    print("Lựa chọn không hợp lệ.")

            elif choice == "3":
                order_id = input("Mã đơn: ")

                cancel_order(book, order_id)
                print(f"Đã hủy đơn {order_id.strip().upper()}")

            elif choice == "4":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lựa chọn không hợp lệ.")

        except (ValueError, LookupError) as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
