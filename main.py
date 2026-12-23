"""Chương trình menu thứ tự lên máy bay Vietjet Air."""

from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                ordered = boarding_order(passengers)

                if not ordered:
                    print("Không còn khách chờ")
                else:
                    for i, (ticket, group, seat) in enumerate(ordered, 1):
                        print(f"{i}. {ticket} | {group} | ghế {seat}")

            elif choice == "2":
                ticket = input("Mã vé: ")
                group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
                seat = input("Ghế: ")

                result = check_in(passengers, ticket, group, seat)
                print(f"Đã check-in {result}")

            elif choice == "3":
                k = input("Số khách: ")
                tickets = board(passengers, k)
                print("Mời lên máy bay:", ", ".join(tickets))

            elif choice == "4":
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()