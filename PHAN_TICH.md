# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô voucher | Chọn cách xem (`1`/`2`), `k` (`str` nếu chọn `2`) | Toàn bộ lô + `Tổng: <n> voucher, giá trị <tổng>k`; hoặc `k` voucher mới nhất trước | Menu phụ sai: `Lựa chọn không hợp lệ.`; `k <= 0` hoặc không nguyên: `Lỗi: Số voucher phải là số nguyên dương`; lô rỗng (Bẫy 2): `Lô voucher đang trống.` |
| 2. Phát thêm voucher | Mã (`str`), giá trị (`str`) | `Đã phát <MÃ> trị giá <v>k. Lô có <n> voucher.` (trùng mã vẫn phát) | Sai định dạng mã / giá trị ngoài `{10, 20, 50, 100}` (Bẫy 3): `Lỗi: <thông báo tương ứng>` |
| 3. Kiểm tra mã trùng | Chọn giải pháp (`1`/`2`) | `Mã trùng: <mã> (<k> lần), ...` xếp tăng dần | Menu phụ sai: `Lựa chọn không hợp lệ.`; không có trùng / lô rỗng / 1 voucher (Bẫy 2): `Không có mã trùng.`; không lặp mã (Bẫy 1), không đổi lô (Bẫy 4) |
| 4. Đo so sánh | Không có | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` với `1000, 2000, 4000` | Không có |
| 5. Thoát | Chọn `5` (hoặc số khác `1-5`) | `Đã khóa lô voucher. Tạm biệt!` và dừng | Menu chính sai (Bẫy 5): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình
1. Khởi tạo lô mẫu bằng `make_vouchers()`.
2. Lặp `while True`: in menu chính, đọc lựa chọn `1-5`.
3. Gọi hàm xử lý tương ứng (`1` xem lô, `2` phát voucher có bắt `ValueError`, `3` tìm trùng theo giải pháp 1 hoặc 2, `4` đo `benchmark`, `5` thoát); nhập sai thì báo lỗi và lặp lại.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1
- **Ý tưởng:** Duyệt từng voucher trong lô; nếu mã chưa từng kiểm tra thì lưu vào `checked` và duyệt lại toàn bộ lô để đếm số lần xuất hiện; nếu `>= 2` thì đưa vào kết quả, cuối cùng sắp xếp tăng dần.
- **Minh họa lô mẫu:** `LZ8K2Q1A` đếm cả lô được `3`; `LZ3M9P0B` đếm được `2`; `LZ7T4R2C` và `LZ1X5W6D` được `1` (bỏ qua). Kết quả: `[('LZ3M9P0B', 2), ('LZ8K2Q1A', 3)]`.
- **Mã giả:**
```text
checked = [], result = []
Lặp từng voucher trong vouchers:
    Nếu mã đã trong checked: bỏ qua
    Thêm mã vào checked; đếm số lần mã xuất hiện trong vouchers
    Nếu count >= 2: thêm (mã, count) vào result
Sắp xếp result và trả về
```

### Giải pháp 2
- **Ý tưởng:** Duyệt lô đúng 1 lần và dùng `dict` `counts` để cộng dồn số lần xuất hiện của từng mã; sau đó lọc các mã có `counts[mã] >= 2` rồi sắp xếp tăng dần.
- **Minh họa lô mẫu:** Sau 1 lượt duyệt: `counts = {'LZ8K2Q1A': 3, 'LZ3M9P0B': 2, 'LZ7T4R2C': 1, 'LZ1X5W6D': 1}`; lọc `>= 2` và sắp xếp được `[('LZ3M9P0B', 2), ('LZ8K2Q1A', 3)]`.
- **Mã giả:**
```text
counts = {}
Lặp từng voucher trong vouchers: tăng counts[mã] lên 1
result = [(mã, counts[mã]) với các mã có counts[mã] >= 2]
Sắp xếp result và trả về
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | `O(n²)` (`412.1 ms` với `n = 4.000`) | `O(n + k log k)` với `k` là số mã trùng (`0.5 ms` với `n = 4.000`) |
| Bộ nhớ phụ | `O(n)` (lưu `checked` và `result`) | `O(n)` (lưu `dict` `counts` và `result`) |
| Độ dễ đọc | Đơn giản, dùng 2 vòng `for` cơ bản | Ngắn gọn, dễ đọc |
| Dễ bảo trì | Dễ hiểu nhưng chậm khi mở rộng | Tách rõ bước đếm và bước lọc |
| Phù hợp lô 200.000 mã | Không phù hợp (chạy quá lâu) | Phù hợp (chạy 200.000 mã dưới 2 giây) |

Phiên bản Python, máy đo: Python 3.14.5, Windows

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 22.8 | 0.1 |
| 2.000 | 94.4 | 0.2 |
| 4.000 | 412.1 | 0.5 |

Lựa chọn và lý do: Chọn **Giải pháp 2** cho lô 200.000 mã vì chỉ duyệt lô một lần rồi đếm bằng `dict`, nhanh hơn hàng trăm lần so với giải pháp 1 và kịp thời gian trước giờ mở bán 11.11.
