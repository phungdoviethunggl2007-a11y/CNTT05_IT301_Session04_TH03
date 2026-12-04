# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `clean(text)` | Chuỗi mã vận đơn (`str`) | Chuỗi đã viết hoa, bỏ dấu cách và dấu `-` | Chuỗi rỗng trả về `""` |
| `normalize(text)` | Chuỗi mã vận đơn (`str`) | Mã đúng dạng `JT` + 10 chữ số | `Mã vận đơn phải gồm JT và 10 chữ số` |
| `is_valid(code)` | Chuỗi mã đã chuẩn hóa (`str`) | `True` nếu đúng Luhn, ngược lại `False` | Mã sai chữ số kiểm tra trả về `False` |
| `check_digit(body)` | Chuỗi gồm 9 chữ số (`str`) | Chữ số kiểm tra từ 0 đến 9 | `Lỗi: Cần đúng 9 chữ số` |
| `invalid_codes(codes)` | Danh sách mã (`list`) | Danh sách các mã sai, giữ thứ tự ban đầu | Mã sai định dạng hoặc sai chữ số kiểm tra được đưa vào danh sách sai |
| `receive(parcels, code_text, name)` | Danh sách đơn, mã vận đơn và tên người nhận | Thêm đơn mới vào danh sách và trả về đơn vừa thêm | Sai định dạng, sai chữ số kiểm tra, mã trùng hoặc tên trống |

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn đã nhận bằng `make_parcels()`.
2. Hiển thị menu chính gồm 5 chức năng:
   - **1. Kiểm tra mã vận đơn:** Chọn kiểm tra một mã hoặc tính chữ số kiểm tra.
   - **2. Nhận đơn:** Nhập mã vận đơn và tên người nhận, sau đó kiểm tra dữ liệu trước khi thêm vào danh sách.
   - **3. Kiểm tra lô mã:** Nhập nhiều mã cách nhau bằng dấu phẩy, lọc các mã sai và đếm số mã hợp lệ.
   - **4. Xem đơn đã nhận:** Hiển thị danh sách đơn hàng.
   - **5. Thoát:** Kết thúc chương trình.
3. Nếu dữ liệu nhập không hợp lệ, chương trình in thông báo lỗi.
4. Nếu lựa chọn menu không hợp lệ, chương trình thông báo và quay lại menu chính.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean` | `text == ""` thì trả về chuỗi rỗng | Xử lý ký tự đầu, bỏ qua dấu cách hoặc dấu `-`, rồi gọi `clean(text[1:])` | Mỗi lần gọi làm chuỗi ngắn đi 1 ký tự, đến khi chuỗi rỗng |
| `luhn_sum` | `digits == ""` thì trả về `0` | Lấy chữ số cuối, xử lý gấp đôi nếu cần, rồi gọi `luhn_sum(digits[:-1], not double)` | Mỗi lần gọi bỏ đi 1 chữ số, đến khi không còn chữ số |
| `invalid_codes` | `codes == []` thì trả về `[]` | Kiểm tra mã đầu tiên, nếu sai thì thêm vào kết quả, sau đó gọi `invalid_codes(codes[1:])` | Mỗi lần gọi bỏ đi 1 phần tử, đến khi danh sách rỗng |

### Chạy tay `luhn_sum("8402193752", False)`

Hàm duyệt từ phải sang trái. Chữ số cuối cùng ban đầu không gấp đôi, sau mỗi tầng thì đổi trạng thái gấp đôi.

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---:|---:|---|---:|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có | 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có | 7 |
| **Tổng** | | | **40** |

Giải thích: Khi gấp đôi chữ số 5 được 10, lấy 10 - 9 = 1. Chữ số 8 được gấp đôi thành 16, lấy 16 - 9 = 7.

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

Trong Python, thao tác `text[1:]` tạo ra một chuỗi mới và phải sao chép các ký tự còn lại.

- Với chuỗi có độ dài `n`, lần gọi đầu tiên sao chép khoảng `n - 1` ký tự.
- Những lần tiếp theo sao chép `n - 2`, `n - 3`, ... cho đến 0 ký tự.
- Tổng số ký tự được sao chép xấp xỉ:

\[
(n-1)+(n-2)+...+1 = \frac{n(n-1)}{2}
\]

Vì vậy, chi phí thời gian của `clean` khi dùng `text[1:]` là **O(n²)**, không phải O(n).

Tương tự, `luhn_sum` dùng `digits[:-1]` cũng có chi phí chép chuỗi tổng cộng **O(n²)**.

Với `invalid_codes`, việc dùng `codes[1:]` cũng tạo danh sách mới sau mỗi lần gọi, nên tổng chi phí sao chép danh sách là **O(n²)**.