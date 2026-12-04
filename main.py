
"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express.
Chạy: python main.py
"""

from van_don import  make_parcels,normalize,is_valid,check_digit,invalid_codes,receive



def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Menu phụ kiểm tra mã và tính chữ số kiểm tra."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()
    if choice == "1":
        code_text = input("Mã vận đơn: ")
        try:
            code = normalize(code_text)
            if is_valid(code):
                print(f"Mã {code} hợp lệ.")
            else:
                print(f"Mã {code} sai chữ số kiểm tra.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif choice == "2":
        body = input("9 chữ số đầu: ").strip()
        if len(body) != 9 or not body.isdigit():
            print("Lỗi: Cần đúng 9 chữ số")
        else:
            digit = check_digit(body)
            print(f"Mã đầy đủ: JT{body}{digit}")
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
                parcel = receive(parcels, code_text, name)
                print(
                    f"Đã nhận {parcel[0]} cho {parcel[1]}. "
                    f"Có {len(parcels)} đơn."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            text = input(
                "Nhập các mã vận đơn, cách nhau bởi dấu phẩy: "
            )
            if text.strip() == "":
                codes = []
            else:
                codes = text.split(",")
            wrong_codes = invalid_codes(codes)
            total = len(codes)
            valid_count = total - len(wrong_codes)
            print(f"Hợp lệ {valid_count}/{total} mã.")
            if wrong_codes:
                print("Mã sai: " + ", ".join(wrong_codes))

        elif choice == "4":
            print("===== DANH SÁCH ĐƠN ĐÃ NHẬN =====")
            def display_parcels(index):
                if index == len(parcels):
                    return
                print(
                    f"{index + 1}. {parcels[index][0]} | "
                    f"{parcels[index][1]}"
                )
                display_parcels(index + 1)
            if parcels == []:
                print("Chưa có đơn hàng nào.")
            else:
                display_parcels(0)
        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
