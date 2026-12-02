"""Chương trình menu dòng lệnh bảng doanh số TGDĐ."""

from doanh_so import (
    make_staff,
    format_staff,
    add_sales,
    remove_staff,
    ranking,
    best_and_worst,
    count_kpi,
    average_sales
)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In danh sách nhân viên kèm số thứ tự."""
    for index, employee in enumerate(rows, start=1):
        print(f"{index}. {format_staff(employee)}")


def view_menu(staff):
    """Menu phụ xem bảng doanh số."""
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    if not staff:
        print(EMPTY)
        return

    if choice == "1":
        print_rows(staff)
    else:
        print_rows(ranking(staff))


def update_menu(staff):
    """Menu phụ cập nhật nhân viên."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn thao tác: ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Mã nhân viên: ").strip()

    try:
        if choice == "1":
            amount = input("Doanh số đơn mới (triệu): ")

            employee = add_sales(staff, code, amount)

            print(f"Đã cập nhật: {format_staff(employee)}")

        else:
            employee = remove_staff(staff, code)

            # In đúng thông báo mà đề kiểm tra yêu cầu.
            print(
                f"Đã xóa {employee[0]} - {employee[1]}. "
                f"Còn {len(staff)} nhân viên."
            )

    except ValueError as error:
        print(f"Lỗi: {error}")


def stats_menu(staff):
    """Menu phụ thống kê doanh số."""
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    if not staff:
        print(EMPTY)
        return

    if choice == "1":
        threshold = input("Ngưỡng KPI (triệu): ")

        try:
            count = count_kpi(staff, threshold)

            print(
                f"Đạt KPI {int(threshold.strip())} triệu: "
                f"{count}/{len(staff)} nhân viên."
            )

        except ValueError as error:
            print(f"Lỗi: {error}")

    else:
        average = average_sales(staff)

        # Làm tròn một chữ số thập phân và đổi dấu chấm thành dấu phẩy.
        average_text = f"{average:.1f}".replace(".", ",")

        # Dấu chấm cuối câu là bắt buộc theo kiem_tra.py.
        print(f"Doanh số trung bình: {average_text} triệu.")


def main():
    """Vòng lặp menu chính."""
    staff = make_staff()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(staff)

        elif choice == "2":
            update_menu(staff)

        elif choice == "3":
            highest, lowest = best_and_worst(staff)

            if highest is None:
                print(EMPTY)
            else:
                print(f"Cao nhất: {format_staff(highest)}")
                print(f"Thấp nhất: {format_staff(lowest)}")

        elif choice == "4":
            stats_menu(staff)

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()