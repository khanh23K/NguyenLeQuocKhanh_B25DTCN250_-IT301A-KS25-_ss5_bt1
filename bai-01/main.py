"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if bills == []:
        print("Chưa có hóa đơn nào.")
        return
    for i in range(len(bills)):
        print(f"{i + 1}. {money(bills[i])}")
    points = total_points(bills)
    member_tier = tier(points)
    print(f"Điểm: {points} - Hạng: {member_tier}")
def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    try:
        threshold = int(input("Ngưỡng (đồng): "))

        # Kiểm tra ngưỡng phải lớn hơn 0.
        if threshold <= 0:
            print("Lỗi: Ngưỡng phải là số nguyên dương")
            return

    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    # Gọi hàm đệ quy để đếm hóa đơn.
    result = count_big(bills, threshold)

    print(f"Có {result} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()

    while True:
        show_menu()

        try:
            choice = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        # Kiểm tra lựa chọn.
        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        # Chức năng 1: Xem lịch sử.
        if choice == 1:
            show_history(bills)

        # Chức năng 2: Thêm hóa đơn.
        elif choice == 2:
            amount_text = input("Số tiền hóa đơn (đồng): ")

            try:
                amount = add_bill(bills, amount_text)

                points = total_points(bills)

                print(
                    f"Đã thêm hóa đơn {money(amount)}. "
                    f"Điểm mới: {points}."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Đếm hóa đơn lớn.
        elif choice == 3:
            count_menu(bills)

        # Chức năng 4: Tìm hóa đơn lớn nhất.
        elif choice == 4:
            result = largest(bills)

            if result is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(result)}")

        # Chức năng 5: Thoát.
        elif choice == 5:
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break


if __name__ == "__main__":
    main()
