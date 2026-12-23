# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thứ tự | Không | Danh sách theo thứ tự ưu tiên | Không còn khách chờ |
| Check-in | Mã vé, nhóm, ghế (str) | Đã check-in | Mã vé sai, trùng mã, nhóm sai, ghế sai hoặc trùng |
| Mời khách | Số khách (int) | Danh sách mã vé được mời | Số khách không hợp lệ |
| Thoát | Không | Kết thúc chương trình | Không |

## 2. Luồng chương trình

- Khởi tạo 6 hành khách mẫu.
- Hiển thị menu và nhận lựa chọn.
- Kiểm tra dữ liệu.
- Thực hiện xem, check-in hoặc mời khách.
- Nếu có lỗi, thông báo và quay lại menu.
- Lặp lại đến khi chọn 4.

## 3. Khóa so sánh ba tiêu chí

Khóa: (group_rank, -row, letter).

- Hỗ trợ đặc biệt: 0.
- SkyBoss: 1.
- Thường: 2.
- Dùng -row để xếp hàng lớn trước.
- Chữ ghế tăng dần từ A đến F.

Ví dụ:
VJ1005: (2, -31, A)
VJ1003: (2, -31, F)

VJ1005 đứng trước VJ1003.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Giải thuật:
- Sao chép danh sách hành khách.
- Lấy phần tử i làm key.
- Dịch các phần tử có khóa lớn hơn sang phải.
- Chèn key vào đúng vị trí.
- Lặp lại đến hết danh sách.

Lưu đồ:

Bắt đầu
   |
Sao chép danh sách
   |
Lấy key
   |
Dịch phần tử lớn hơn
   |
Chèn key
   |
Còn phần tử? -- Có --> Lấy key tiếp theo
   |
 Không
   |
Trả kết quả

Chạy tay (viết tắt VJ1001 thành 1,...):

| Lượt | Thứ tự hành khách |
|---|---|
| Ban đầu | 1, 2, 3, 4, 5, 6 |
| 1 | 2, 1, 3, 4, 5, 6 |
| 2 | 2, 3, 1, 4, 5, 6 |
| 3 | 4, 2, 3, 1, 5, 6 |
| 4 | 4, 2, 5, 3, 1, 6 |
| 5 | 4, 2, 6, 5, 3, 1 |

Big-O:
- Tốt nhất: O(n).
- Xấu nhất: O(n^2).
- Bộ nhớ phụ: O(n) do sao chép danh sách.