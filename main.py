"""Chương trình menu dòng lệnh tính cước taxi Vinasun. Chạy: python main.py"""
from cuoc_taxi import LIMITS, RATES, NAMES, money, show_km, check_car, parse_km, tier_of, fare, many_trips


def show_menu(car):
    """Có sẵn. In menu chính kèm loại xe đang chọn."""
    print()
    print("===== VINASUN - TÍNH CƯỚC (%s) =====" % NAMES[car].upper())
    print("1. Xem bảng cước")
    print("2. Chọn loại xe")
    print("3. Tính cước một chuyến")
    print("4. Tính cước nhiều chuyến")
    print("5. Thoát")


def show_table(car):
    """Có sẵn. In bảng cước của loại xe car."""
    lows = [0] + LIMITS
    for k, rate in enumerate(RATES[car]):
        to = "đến " + show_km(LIMITS[k]) if k < len(LIMITS) else "trên " + show_km(lows[k])
        print("Bậc %d (%s): %s/km" % (k + 1, to, money(rate)))


def show_trip(tenths, tier, cost):
    """Đánh số bậc từ 1 khi hiển thị cho tài xế."""
    print(f"{show_km(tenths)} | bậc {tier + 1} | {money(cost)}")


def main():
    """Vòng lặp menu; bắt đầu với xe 4 chỗ; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    car = "4"
    while True:
        show_menu(car)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_table(car)
            elif choice == "2":
                print("4. Xe 4 chỗ")
                print("7. Xe 7 chỗ")
                car = check_car(input("Chọn loại xe (4/7): "))
                print(f"Đang tính cho {NAMES[car]}")
            elif choice == "3":
                tenths = parse_km(input("Quãng đường (km): "))
                show_trip(tenths, tier_of(tenths), fare(car, tenths))
            elif choice == "4":
                text = input("Các chuyến (km, cách nhau bằng dấu ;): ")
                # Chỉ bắt đầu in khi toàn bộ danh sách đã hợp lệ.
                trips = many_trips(car, text)
                total = 0
                for tenths, tier, cost in trips:
                    show_trip(tenths, tier, cost)
                    total += cost
                print(f"Tổng {len(trips)} chuyến: {money(total)}")
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            break

    print("Tạm biệt!")


if __name__ == "__main__":
    main()
