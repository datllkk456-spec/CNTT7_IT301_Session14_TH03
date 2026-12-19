"""Giao diện dòng lệnh quản lý đơn thuốc."""

from don_thuoc import make_book


def print_menu():
    print("\n===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    book = make_book()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                raw_items = input("Thuốc: ")

                # Gọi hàm tạo đơn
                order = book.create_order(phone, raw_items)
                print(f"Tạo đơn thành công: {order['order_id']}")

            elif choice == "2":
                phone = input("Số điện thoại: ")

                print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                sub_choice = input("Chọn: ").strip()

                result = book.lookup_customer(phone)

                if sub_choice == "1":
                    print("Các đơn:", ", ".join(result["order_ids"]))

                elif sub_choice == "2":
                    print(
                        f"Mua nhiều nhất: {result['most_purchased']} "
                        f"({result['most_purchased_quantity']})"
                    )

                else:
                    print("Lựa chọn không hợp lệ.")

            elif choice == "3":
                order_id = input("Mã đơn: ")
                book.cancel_order(order_id)
                print(f"Đã hủy đơn {order_id}.")

            elif choice == "4":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lựa chọn không hợp lệ.")

        except (ValueError, LookupError) as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
