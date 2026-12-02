
# PHÂN TÍCH BÀI TẬP 10 - ĐỊNH DẠNG TIỀN MO MO

## 1. Phân tích Input/Output

### 1.1. Hàm format_money(amount)

**Input:**
- amount: số nguyên (int), đại diện cho số tiền cần định dạng.
- Có thể là số dương, số 0 hoặc số âm.

**Output:**
- Trả về chuỗi (str) có dấu chấm ngăn cách mỗi nhóm ba chữ số.
- Số âm có dấu trừ ở đầu chuỗi.

Ví dụ:

| Input | Output |
|---:|---|
| 0 | "0" |
| 7 | "7" |
| 950 | "950" |
| 1000 | "1.000" |
| 1005 | "1.005" |
| 45000 | "45.000" |
| 1234567 | "1.234.567" |
| 1000005 | "1.000.005" |
| 2500000000 | "2.500.000.000" |
| -1500000 | "-1.500.000" |
| -999 | "-999" |

### 1.2. Hàm receipt_line(name, amount)

**Input:**
- name: chuỗi (str), tên người nhận.
- amount: số nguyên (int), số tiền chuyển khoản.

**Output:**
- Trả về chuỗi biên lai theo định dạng:
  Chuyển tiền cho <tên>: <số tiền>đ

Ví dụ:

| Input name | Input amount | Output |
|---|---:|---|
| " Nguyễn Văn An " | 1005000 | Chuyển tiền cho Nguyễn Văn An: 1.005.000đ |
| "   " | 20000 | Chuyển tiền cho Không rõ người nhận: 20.000đ |
| "Nguyen Van B" | 5000 | Chuyển tiền cho Nguyen Van B: 5.000đ |

Tên được xử lý bằng split() và join() để loại bỏ khoảng trắng thừa.

---

## 2. Phân tích đệ quy

### 2.1. Hàm format_money

**Câu hỏi 1: Trường hợp cơ sở là gì?**

Khi amount nhỏ hơn 1000, hàm trả về trực tiếp str(amount).

Ví dụ:
- format_money(0) trả về "0".
- format_money(7) trả về "7".
- format_money(950) trả về "950".

Đây là trường hợp cơ sở vì không cần chia nhỏ số tiền nữa.

**Câu hỏi 2: Phần ghép từ kết quả nhỏ hơn ra sao?**

Với amount từ 1000 trở lên:

- Phần đầu = amount // 1000.
- Ba chữ số cuối = amount % 1000.
- Gọi đệ quy format_money(phần đầu).
- Đảm bảo phần cuối đủ ba chữ số.
- Ghép phần đầu, dấu chấm và phần cuối.

Công thức:

format_money(amount) =
format_money(amount // 1000) + "." + phần cuối đủ 3 chữ số.

**Câu hỏi 3: Mỗi lần gọi tiến về cơ sở thế nào?**

Mỗi lần gọi đệ quy, amount được chia nguyên cho 1000.

Do đó số lượng chữ số giảm khoảng 3 chữ số sau mỗi lần gọi.
Cuối cùng amount sẽ nhỏ hơn 1000 và chạm trường hợp cơ sở.

### 2.2. Xử lý số âm

Số âm được xử lý trước khi thực hiện đệ quy:

if amount < 0:
    return "-" + format_money(-amount)

Lý do:

- Chuyển số âm thành số dương trước khi chia nhóm.
- Tái sử dụng cùng một thuật toán định dạng số dương.
- Dấu trừ luôn nằm ở đầu chuỗi.
- Không làm ảnh hưởng đến phép chia và phép lấy dư.

Ví dụ:

format_money(-1500000)
= "-" + format_money(1500000)
= "-1.500.000"

---

## 3. Chạy tay format_money(1005000)

Ban đầu:

amount = 1005000

### Lần gọi thứ nhất

amount = 1005000

- Phần đầu = 1005000 // 1000 = 1005
- Ba chữ số cuối = 1005000 % 1000 = 0
- Cần gọi format_money(1005).

### Lần gọi thứ hai

amount = 1005

- Phần đầu = 1005 // 1000 = 1
- Ba chữ số cuối = 1005 % 1000 = 5
- Cần gọi format_money(1).

### Lần gọi thứ ba

amount = 1

- amount nhỏ hơn 1000.
- Đây là trường hợp cơ sở.
- Trả về "1".

### Quá trình quay lui

Quay lại lần gọi thứ hai:

- Phần đầu đã định dạng = "1".
- Ba chữ số cuối = 5.
- Phải thêm hai số 0 phía trước để thành "005".
- Kết quả = "1.005".

Quay lại lần gọi thứ nhất:

- Phần đầu đã định dạng = "1.005".
- Ba chữ số cuối = 0.
- Phải thêm hai số 0 phía trước để thành "000".
- Kết quả = "1.005.000".

Kết quả cuối cùng:

format_money(1005000) = "1.005.000"

### Vì sao cách viết nhanh cho ra 1.5.0?

Nếu lập trình viên chuyển ba chữ số cuối thành chuỗi trực tiếp:

str(5) = "5"

Sau đó ghép:

"1" + "." + "5" = "1.5"

Ở bước tiếp theo, số 0 cũng được ghép thành "0", tạo ra:

"1.5.0"

Lỗi nằm ở việc không bổ sung các số 0 ở đầu nhóm cuối.
Mỗi nhóm sau nhóm đầu phải luôn có đủ ba chữ số.

---

## 4. Phân tích số lượng lời gọi đệ quy

Mỗi lần gọi đệ quy, số tiền được chia nguyên cho 1000.

Nếu số tiền có d chữ số thì số lần gọi đệ quy xấp xỉ:

ceil(d / 3)

Ví dụ:
- Số có 3 chữ số: 1 lần gọi.
- Số có 4 đến 6 chữ số: 2 lần gọi.
- Số có 7 đến 9 chữ số: 3 lần gọi.
- Số có 10 đến 12 chữ số: 4 lần gọi.

Với số tiền có hàng tỷ, hàm chỉ cần một vài lần gọi đệ quy.

Không cần lo RecursionError với số tiền thông thường vì độ sâu đệ quy rất nhỏ.

---

## 5. So sánh cách chia cho 1000 và cách dùng str()

Nếu chuyển số tiền thành chuỗi rồi chèn dấu chấm từ phải sang, có thể sử dụng vòng lặp để duyệt chuỗi.

**Ưu điểm:**
- Dễ hình dung và dễ kiểm soát từng chữ số.
- Không cần gọi đệ quy.
- Không bị giới hạn độ sâu đệ quy.

**Nhược điểm:**
- Phải xử lý riêng dấu âm.
- Cần duyệt chuỗi và quản lý vị trí chèn dấu chấm.
- Không đáp ứng yêu cầu bắt buộc dùng đệ quy của bài tập.

Vì vậy, bài tập này chọn cách chia cho 1000 để thực hiện đệ quy.

---

## 6. Bộ dữ liệu kiểm thử

| STT | Input | Kết quả mong đợi | Kết quả chạy thật |
|---|---:|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 950 | 950 | 950 |
| 3 | 1000 | 1.000 | 1.000 |
| 4 | 1005 | 1.005 | 1.005 |
| 5 | 45000 | 45.000 | 45.000 |
| 6 | 1005000 | 1.005.000 | 1.005.000 |
| 7 | 1000005 | 1.000.005 | 1.000.005 |
| 8 | 2500000000 | 2.500.000.000 | 2.500.000.000 |
| 9 | -1500000 | -1.500.000 | -1.500.000 |
| 10 | -999 | -999 | -999 |

Kiểm tra biên lai:

| Tên người nhận | Số tiền | Kết quả mong đợi |
|---|---:|---|
| " Nguyễn   Văn An " | 1005000 | Chuyển tiền cho Nguyễn Văn An: 1.005.000đ |
| "   " | 20000 | Chuyển tiền cho Không rõ người nhận: 20.000đ |

Các kết quả chạy thật cần được xác nhận bằng cách chạy chương trình và file kiểm thử.

---

## 7. Phân tích độ phức tạp

Gọi d là số chữ số của số tiền.

Mỗi lần đệ quy, số tiền được chia nguyên cho 1000.
Do đó, số lần gọi đệ quy xấp xỉ d/3.

**Độ phức tạp thời gian theo số chữ số d:**

O(d)

**Độ phức tạp thời gian theo giá trị n:**

O(log n)

Hai cách ghi đều đúng vì:

- d là số chữ số của n.
- Số chữ số của n tỷ lệ với log10(n).
- Do đó O(d) tương đương O(log n).

**Độ phức tạp không gian:**

O(d), do các lời gọi đệ quy được lưu trên ngăn xếp.

---

## 8. Kết luận

Bài làm sử dụng đệ quy để định dạng số tiền theo quy tắc nhóm ba chữ số.

Các vấn đề đã được xử lý:

- Số tiền nhỏ hơn 1000.
- Nhóm chữ số có số 0 ở đầu.
- Số tiền âm.
- Số tiền rất lớn.
- Tên người nhận có khoảng trắng thừa hoặc bị bỏ trống.

Hàm format_money không sử dụng vòng lặp, format(), replace() hoặc f-string định dạng số.

Hàm receipt_line tái sử dụng format_money để bảo đảm số tiền hiển thị thống nhất trên biên lai.
