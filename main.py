"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(render(hall))
            available, total = free_count(hall)
            print(f"Còn trống {available}/{total} ghế")
        elif choice in ("2", "3"):
            text = input("Ghế (ví dụ C5): ")
            try:
                if choice == "2":
                    seat_name = book(hall, text)
                    print(f"Đã đặt ghế {seat_name}.")
                else:
                    seat_name = cancel(hall, text)
                    print(f"Đã hủy ghế {seat_name}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            text = input("Số người: ")
            try:
                group_size = int(text)
                if not 1 <= group_size <= 10:
                    raise ValueError("Số người phải là số nguyên từ 1 đến 10")
                block = find_block(hall, group_size)
                if block is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    print(f"Gợi ý: {block[0]} đến {block[1]}")
            except ValueError:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
