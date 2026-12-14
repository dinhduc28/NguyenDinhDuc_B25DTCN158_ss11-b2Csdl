# PHÂN TÍCH – SAPO PRINT TEMPLATE CLI

## 1. Phân tích bài toán

Chương trình mô phỏng chức năng quản lý và kiểm tra mẫu in hóa đơn của Sapo.

Mẫu in có thể chứa ba loại ngoặc:
- Ngoặc tròn: `()`
- Ngoặc vuông: `[]`
- Ngoặc nhọn: `{}`

Nội dung nằm trong dấu nháy kép `"..."` được xem là chữ in nguyên văn. Các dấu ngoặc bên trong không được kiểm tra.

Chương trình sử dụng LinkedStack để kiểm tra thứ tự đóng mở ngoặc.

Mỗi phần tử trong Stack lưu:
- Ký tự ngoặc mở.
- Vị trí xuất hiện của ngoặc đó.

Ví dụ: `("(", 6)` có nghĩa là dấu ngoặc mở `(` xuất hiện ở vị trí 6.

## 2. Input và Output

### Chức năng 1: Xem các mẫu in

Input: Người dùng chọn 1.

Xử lý: Duyệt danh sách mẫu in và đánh số thứ tự.

Output:
```text
1. Khách: {ten_khach} - Đơn [ma_don]
2. Tổng tiền: (tong_tien) đồng
3. Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}
```

Nếu danh sách rỗng:
```text
Chưa có mẫu in
```

### Chức năng 2: Thêm mẫu in

Input: Người dùng nhập một mẫu in.

Xử lý:
1. Xóa khoảng trắng ở hai đầu.
2. Kiểm tra mẫu có rỗng không.
3. Kiểm tra độ dài không quá 200 ký tự.
4. Kiểm tra thứ tự ngoặc bằng LinkedStack.
5. Nếu hợp lệ thì thêm vào danh sách.
6. Nếu không hợp lệ thì thông báo lỗi.

Output khi thành công:
```text
Đã thêm mẫu in
```

Các trường hợp lỗi:

Mẫu rỗng:
```text
Lỗi: Mẫu in không được để trống
```

Mẫu dài hơn 200 ký tự:
```text
Lỗi: Mẫu in không được dài quá 200 ký tự
```

Ngoặc sai: Hiển thị thông báo lỗi kèm vị trí.

Mẫu sai không được thêm vào danh sách.

### Chức năng 3: Kiểm tra một mẫu

Input: Người dùng chọn 3.

Menu phụ:
```text
1. Chỉ báo đúng/sai  2. Chi tiết lỗi
```

Cách 1: Chỉ báo đúng/sai.

Nếu mẫu hợp lệ:
```text
Hợp lệ
```

Nếu mẫu không hợp lệ:
```text
Không hợp lệ
```

Cách 2: Chi tiết lỗi.

Nếu mẫu hợp lệ:
```text
Hợp lệ
```

Nếu mẫu không hợp lệ, hiển thị vị trí và nguyên nhân.

Ví dụ:
```text
Mẫu in: Giảm (10%]
Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6
```

Các lỗi có thể gặp:
- Ngoặc đóng không có ngoặc mở.
- Ngoặc đóng không khớp với ngoặc mở.
- Nháy kép chưa đóng.
- Ngoặc mở chưa đóng.
- Mẫu rỗng hoặc dài hơn 200 ký tự.

### Chức năng 4: Thoát

Input: Người dùng chọn 4.

Output:
```text
Đã thoát chương trình.
```

Nếu nhập lựa chọn menu chính không hợp lệ:
```text
Lỗi: Vui lòng chọn chức năng từ 1 đến 4
```

Nếu nhập lựa chọn menu phụ không hợp lệ:
```text
Lỗi: Vui lòng chọn cách kiểm tra 1 hoặc 2
```

## 3. Phân tích các bẫy dữ liệu

### Bẫy 1: Đúng số lượng nhưng sai thứ tự

Dữ liệu:
```text
([)]
```

Dù có hai ngoặc mở và hai ngoặc đóng nhưng thứ tự không đúng.

Khi gặp dấu `)` ở vị trí 3, đỉnh Stack là dấu `[` ở vị trí 2.

Hai dấu ngoặc không khớp.

Kết quả:
```text
Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2
```

### Bẫy 2: Ngoặc trong nháy kép

Dữ liệu:
```text
"{" "}"
```

Các dấu ngoặc nằm trong nháy kép nên không được đưa vào Stack.

Kết quả:
```text
Hợp lệ
```

Nếu mẫu:
```text
"Xin chao
```

Dấu nháy kép chưa được đóng.

Kết quả:
```text
Vị trí 1: dấu '"' chưa được đóng
```

### Bẫy 3: Lỗi đầu tiên

Dữ liệu:
```text
a)(
```

Khi duyệt:
- Ký tự a: bỏ qua.
- Ký tự ): không có ngoặc mở tương ứng.

Chương trình phải báo lỗi ngay tại vị trí 2, không tiếp tục kiểm tra dấu `(` ở vị trí 3.

Kết quả:
```text
Vị trí 2: dấu ')' không có dấu mở tương ứng
```

### Bẫy 4: Còn nhiều ngoặc mở

Dữ liệu:
```text
{[(
```

Sau khi duyệt, Stack còn ba phần tử:

```text
Đáy
 |
 v
{ ở vị trí 1
[ ở vị trí 2
( ở vị trí 3
 ^
 |
Đỉnh
```

Ngoặc mở gần cuối nhất là `(` ở vị trí 3.

Kết quả:
```text
Vị trí 3: dấu '(' chưa được đóng
```

### Bẫy 5: Nhập sai dữ liệu

Các trường hợp cần kiểm tra:
- Mẫu rỗng.
- Mẫu dài hơn 200 ký tự.
- Menu chính không hợp lệ.
- Menu phụ không hợp lệ.

Chương trình phải thông báo lỗi và tiếp tục chạy, không bị dừng.

## 4. Chạy tay hàm check_template

### Trường hợp 1: Giảm (10%]

Mẫu:
```text
Giảm (10%]
```

Duyệt từng ký tự:

| Vị trí | Ký tự | Xử lý | Stack |
|---|---|---|---|
| 1 | G | Bỏ qua | [] |
| 2 | i | Bỏ qua | [] |
| 3 | ả | Bỏ qua | [] |
| 4 | m | Bỏ qua | [] |
| 5 | Khoảng trắng | Bỏ qua | [] |
| 6 | ( | Push | [(, 6)] |
| 7 | 1 | Bỏ qua | [(, 6)] |
| 8 | 0 | Bỏ qua | [(, 6)] |
| 9 | % | Bỏ qua | [(, 6)] |
| 10 | ] | Kiểm tra | [(, 6)] |

Tại vị trí 10:
- Gặp dấu `]`.
- Đỉnh Stack là dấu `(` ở vị trí 6.
- Dấu `]` cần dấu `[`.
- Hai dấu không khớp.

Kết quả:
```text
Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6
```

### Trường hợp 2: ([)]

Mẫu:
```text
([)]
```

Duyệt từng ký tự:

| Vị trí | Ký tự | Xử lý | Stack |
|---|---|---|---|
| 1 | ( | Push | [(, 1)] |
| 2 | [ | Push | [(, 1), ([, 2)] |
| 3 | ) | Kiểm tra | [(, 1), ([, 2)] |

Tại vị trí 3:
- Gặp dấu `)`.
- Đỉnh Stack là dấu `[` ở vị trí 2.
- Dấu `)` cần dấu `(`.
- Hai dấu không khớp.

Kết quả:
```text
Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2
```

Chương trình dừng kiểm tra ngay tại lỗi đầu tiên.

## 5. Luồng hoạt động của chương trình

```text
BẮT ĐẦU
   |
   v
Khởi tạo danh sách mẫu in
   |
   v
Hiển thị menu chính
   |
   v
Nhập lựa chọn
   |
   +---- 1: Xem mẫu in
   |
   +---- 2: Thêm mẫu in
   |        |
   |        +-- Nhập mẫu
   |        +-- Làm sạch dữ liệu
   |        +-- Kiểm tra rỗng và độ dài
   |        +-- Kiểm tra ngoặc
   |        +-- Hợp lệ thì thêm
   |        +-- Không hợp lệ thì báo lỗi
   |
   +---- 3: Kiểm tra mẫu
   |        |
   |        +-- Hiển thị menu phụ
   |        +-- Chọn cách kiểm tra
   |        +-- Nhập mẫu
   |        +-- Kiểm tra bằng LinkedStack
   |        +-- Trả về kết quả
   |
   +---- 4: Thoát
   |
   +---- Khác: Báo lỗi
   |
   v
Quay lại menu chính
   |
   v
KẾT THÚC
```

## 6. Vì sao phải sử dụng Stack?

Nếu chỉ đếm số lượng ngoặc mở và đóng, chương trình không thể xác định chính xác thứ tự của các loại ngoặc.

Ví dụ:
```text
([)]
```

Số lượng:
- Ngoặc mở: 2.
- Ngoặc đóng: 2.

Nếu chỉ đếm, chương trình có thể kết luận sai rằng mẫu hợp lệ.

Trong khi đó, Stack hoạt động theo nguyên tắc LIFO (Last In, First Out).

Nghĩa là phần tử được đưa vào sau sẽ được lấy ra trước.

Khi gặp ngoặc đóng, chương trình kiểm tra với ngoặc mở gần nhất chưa được đóng.

Nhờ vậy, chương trình phát hiện được cả lỗi sai thứ tự và sai loại ngoặc.

## 7. Độ phức tạp thuật toán Big-O

Gọi n là số ký tự của mẫu in.

### Thời gian

Chương trình duyệt từng ký tự tối đa một lần.

Mỗi lần:
- Kiểm tra ký tự.
- Push vào Stack nếu là ngoặc mở.
- Peek và pop nếu là ngoặc đóng hợp lệ.

Các thao tác trên LinkedStack đều có độ phức tạp O(1).

Vì vậy:
- Trường hợp tốt nhất: O(1), nếu phát hiện lỗi ngay đầu mẫu.
- Trường hợp xấu nhất: O(n), nếu phải duyệt hết mẫu.
- Độ phức tạp tổng quát: O(n).

### Bộ nhớ

Trong trường hợp xấu nhất, toàn bộ ký tự đều là ngoặc mở.

Ví dụ:
```text
(((((((((
```

Khi đó tất cả ngoặc mở đều được lưu trong Stack.

Bộ nhớ tối đa là O(n).

Nếu mẫu có nhiều ngoặc mở và đóng xen kẽ hợp lệ thì các ngoặc đã khớp sẽ được lấy ra khỏi Stack.

Do đó, Stack chỉ lưu các ngoặc mở chưa được đóng.

## 8. Kết luận

Chương trình sử dụng LinkedStack để kiểm tra mẫu in hóa đơn của Sapo.

Các nội dung đã thực hiện:
- Cài đặt LinkedStack bằng danh sách liên kết.
- Xây dựng hàm is_balanced() kiểm tra tính cân bằng.
- Kiểm tra ba loại ngoặc.
- Bỏ qua ngoặc nằm trong dấu nháy kép.
- Phát hiện lỗi đầu tiên và vị trí xuất hiện.
- Kiểm tra mẫu rỗng và mẫu quá 200 ký tự.
- Xây dựng menu và xử lý nhập sai.
- Kiểm tra chương trình bằng unittest.

Qua bài tập, em hiểu rõ hơn về cấu trúc dữ liệu Stack, nguyên tắc LIFO và cách áp dụng Stack để kiểm tra tính hợp lệ của biểu thức và mẫu văn bản.
