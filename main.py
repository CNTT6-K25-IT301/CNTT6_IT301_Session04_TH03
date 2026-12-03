
"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""

from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Menu phụ kiểm tra mã hoặc tính chữ số kiểm tra."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()

    if choice == "1":
        code_text = input("Mã vận đơn: ")

        try:
            code = normalize(code_text)

            if is_valid(code):
                print("Mã " + code + " hợp lệ.")
            else:
                print("Mã " + code + " sai chữ số kiểm tra.")

        except ValueError as error:
            print("Lỗi: " + str(error))

    elif choice == "2":
        body = input("9 chữ số đầu: ").strip()

        if len(body) != 9 or not body.isdigit():
            print("Lỗi: Cần đúng 9 chữ số")
        else:
            digit = check_digit(body)
            print("Mã đầy đủ: JT" + body + str(digit))

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính."""
    parcels = make_parcels()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            check_menu()

        elif choice == "2":
            code_text = input("Mã vận đơn: ")
            name = input("Người nhận: ")

            try:
                new_parcel = receive(parcels, code_text, name)

                print(
                    "Đã nhận " + new_parcel[0]
                    + " cho " + new_parcel[1]
                    + ". Có " + str(len(parcels)) + " đơn."
                )

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "3":
            codes_text = input("Nhập các mã vận đơn, cách nhau bởi dấu phẩy: ")

            if codes_text.strip() == "":
                codes = []
            else:
                codes = codes_text.split(",")

            wrong_codes = invalid_codes(codes)
            total_codes = len(codes)
            valid_count = total_codes - len(wrong_codes)

            print(
                "Hợp lệ " + str(valid_count)
                + "/" + str(total_codes) + " mã."
            )

            if wrong_codes:
                print("Mã sai: " + ", ".join(wrong_codes))

        elif choice == "4":
            print("===== DANH SÁCH ĐƠN ĐÃ NHẬN =====")

            if not parcels:
                print("Chưa có đơn hàng nào.")
            else:
                def show_parcels(index):
                    if index >= len(parcels):
                        return

                    print(
                        str(index + 1) + ". "
                        + parcels[index][0] + " | "
                        + parcels[index][1]
                    )

                    show_parcels(index + 1)

                show_parcels(0)

        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
