# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Dữ liệu và Input / Output

make_hall Số hàng, số ghế Tạo sơ đồ, mỗi hàng là Kích thước không hợp lệ (nếu có kiểm tra)
(int) list riêng

parse_seat Tên ghế (str) Trả về chỉ số hàng và ghế Lỗi: Ghế không hợp lệ; Lỗi: Ghế ngoài phòng chiếu

book Sơ đồ, tên ghế Đánh dấu ghế X Lỗi: Ghế <ghế> đã có người đặt

cancel Sơ đồ, tên ghế Đánh dấu ghế . Lỗi: Ghế <ghế> chưa được đặt

free_count Sơ đồ Trả về số ghế trống Không có bẫy riêng

find_block Sơ đồ, số người Trả về khối ghế trống đầu Lỗi: Số người phải là số nguyên từ 1 đến 10;
k (int) tiên Không còn đủ ghế liền nhau. |

## 2. Luồng chương trình

1. Tạo phòng mẫu 5 × 10, sau đó đặt từng ghế trong `BOOKED`.
2. In menu và đọc lựa chọn.
3. Với lựa chọn 1, in sơ đồ và số ghế còn trống.
4. Với lựa chọn 2 hoặc 3, đọc tên ghế, gọi hàm nghiệp vụ; in thành công hoặc lỗi, không kết thúc do lỗi dữ liệu.
5. Với lựa chọn 4, đọc số người, kiểm tra 1–10, tìm khối ghế và in gợi ý hoặc thông báo không đủ chỗ. Dữ liệu sai cũng không kết thúc chương trình.
6. Với lựa chọn 5, in lời chào và kết thúc. Mọi lựa chọn menu khác in thông báo lỗi rồi quay lại bước 2.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng `is`

### Dùng phép nhân list: `hall = [["."] * 3] * 2`

```text
hall ──► [ ──┬──► [".", ".", "."]
             └──► (cùng list hàng ở trên)

hall[0] is hall[1]  → True
```

Hai phần tử của list ngoài cùng cùng tham chiếu một list hàng. Do đó, gán `hall[0][1] = "X"` cũng làm ô tương ứng ở `hall[1]` thành `"X"`.

### Cách dùng trong `make_hall`

```text
hall ──► [ ──► [".", ".", "."]
        └──► [".", ".", "."]   (list hàng khác)

hall[0] is hall[1]  → False
```

List comprehension `[["."] * cols for _ in range(rows)]` tạo list mới cho mỗi hàng, nên các hàng không dùng chung tham chiếu và thay đổi một hàng không làm đổi hàng khác.

## 4. Công thức chỉ số và Big-O

Với tên ghế `C5`:

1. Chuyển chữ hàng thành chữ hoa; chỉ số hàng là `ord("C") - ord("A") = 2`.
2. Chỉ số ghế bắt đầu từ 0, nên là `5 - 1 = 4`.
3. Ghế tương ứng là `hall[2][4]`.

Tên ghế được kiểm tra theo định dạng một chữ cái ASCII rồi đến một hoặc nhiều chữ số; sau đó kiểm tra hàng và ghế có nằm trong kích thước phòng hay không.

| Thao tác                | Big-O theo `R`, `C`                          | Lý do                                                                             |
| ----------------------- | -------------------------------------------- | --------------------------------------------------------------------------------- |
| Tạo phòng               | `O(RC)` thời gian, `O(RC)` bộ nhớ            | Khởi tạo từng ô trong `R` hàng, mỗi hàng `C` ghế.                                 |
| Phân tích tên, đặt, hủy | `O(1)` theo kích thước phòng                 | Tên ghế tối đa một chữ hàng và số ghế; truy cập và đổi một ô bằng chỉ số.         |
| Đếm ghế trống           | `O(RC)` thời gian, `O(1)` bộ nhớ phụ         | Duyệt toàn bộ các ô một lần.                                                      |
| Tìm khối `k` ghế        | `O(RC)` thời gian tệ nhất, `O(1)` bộ nhớ phụ | Duyệt từng hàng từ trái sang phải đúng một lượt; reset bộ đếm khi gặp ghế đã đặt. |
