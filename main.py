"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        for i, v in enumerate(vouchers, 1):
            print(f"{i}. {v[0]} | {v[1]}k")
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
    elif choice == "2":
        k_text = input("Số voucher (k): ").strip()
        try:
            k = int(k_text)
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if k <= 0:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        limit = min(k, len(vouchers))
        for i in range(limit):
            v = vouchers[len(vouchers) - 1 - i]
            print(f"{i + 1}. {v[0]} | {v[1]}k")
    else:
        print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        dups = find_duplicates_v1(vouchers)
    elif choice == "2":
        dups = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not dups:
        print("Không có mã trùng.")
        return
    parts = [f"{code} ({cnt} lần)" for code, cnt in dups]
    print("Mã trùng:", ", ".join(parts))


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    prev_t1 = None
    prev_t2 = None
    for n, t1, t2 in rows:
        if prev_t1 is None:
            col1 = f"{t1:.1f}"
            col2 = f"{t2:.1f}"
        else:
            col1 = f"{t1:.1f} (x{t1 / prev_t1:.1f})"
            col2 = f"{t2:.1f} (x{t2 / prev_t2:.1f})"
        print(f"{n} | {col1} | {col2}")
        prev_t1 = t1
        prev_t2 = t2


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code_text = input("Mã voucher: ")
            value_text = input("Giá trị (nghìn đồng): ")
            try:
                v = issue(vouchers, code_text, value_text)
                print(f"Đã phát {v[0]} trị giá {v[1]}k. Lô có {len(vouchers)} voucher.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
