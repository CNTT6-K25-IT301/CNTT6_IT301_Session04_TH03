# PHÂN TÍCH VÀ THIẾT KẾ: MÃ VẬN ĐƠN J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `clean(text)` | Chuỗi `str` chứa mã vận đơn | Chuỗi đã viết hoa, bỏ dấu cách và dấu gạch ngang | Chuỗi rỗng trả về `""` |
| `luhn_sum(digits, double)` | Chuỗi số `str`, trạng thái `bool` | Tổng các chữ số theo thuật toán Luhn | Chuỗi rỗng trả về `0` |
| `check_digit(body)` | Chuỗi `str` gồm 9 chữ số | Chữ số kiểm tra từ 0 đến 9, kiểu `int` | Dữ liệu không đủ 9 chữ số được kiểm tra tại menu |
| `normalize(text)` | Chuỗi mã vận đơn `str` | Mã chuẩn hóa gồm `JT` và 10 chữ số | `Mã vận đơn phải gồm JT và 10 chữ số` |
| `is_valid(code)` | Mã đã chuẩn hóa, đúng định dạng | `True` nếu mã đúng Luhn, ngược lại `False` | Mã sai chữ số kiểm tra trả về `False` |
| `invalid_codes(codes)` | Danh sách mã `list[str]` | Danh sách các mã sai, giữ nguyên thứ tự nhập | Mã sai định dạng hoặc sai chữ số kiểm tra được đưa vào danh sách sai |
| `receive(parcels, code_text, name)` | Danh sách đơn, mã vận đơn và tên người nhận | Thêm đơn mới vào danh sách và trả về đơn vừa nhận | `Mã vận đơn phải gồm JT và 10 chữ số`; `Mã vận đơn sai chữ số kiểm tra`; `Mã <MÃ> đã được nhận`; `Người nhận không được để trống` |
| Chức năng 1: Kiểm tra mã | Lựa chọn menu và mã vận đơn | `Mã JT8402193752 hợp lệ.` | `Mã JT8402193753 sai chữ số kiểm tra.` hoặc thông báo lỗi định dạng |
| Chức năng 1: Tính chữ số kiểm tra | Lựa chọn menu và 9 chữ số đầu | `Mã đầy đủ: JT2604559019` | `Lỗi: Cần đúng 9 chữ số` |
| Chức năng 2: Nhận đơn | Mã vận đơn và tên người nhận | `Đã nhận JT2604559019 cho Phạm Minh Thư. Có 4 đơn.` | In thông báo lỗi tương ứng, không thêm đơn sai |
| Chức năng 3: Kiểm tra lô mã | Chuỗi nhiều mã, cách nhau bằng dấu phẩy | `Hợp lệ 2/4 mã.` | `Mã sai: JT12345, JT9999999990` |
| Chức năng 4: Xem đơn | Không cần dữ liệu nhập thêm | Hiển thị danh sách đơn đã nhận theo thứ tự | `Chưa có đơn hàng nào.` nếu danh sách rỗng |
| Chức năng 5: Thoát | Lựa chọn `5` | `Đã đóng ca nhận hàng. Tạm biệt!` | Chương trình kết thúc |
| Menu không hợp lệ | Lựa chọn ngoài phạm vi | Không có | `Lựa chọn không hợp lệ.` ở menu phụ; `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` ở menu chính |

## 2. Luồng chương trình

### 2.1. Luồng hoạt động tổng quát

1. Chương trình gọi `make_parcels()` để tạo danh sách các đơn hàng mẫu.
2. Hiển thị menu chính gồm 5 chức năng.
3. Người dùng nhập lựa chọn:
   - **Chức năng 1:** Hiển thị menu phụ để kiểm tra một mã hoặc tính chữ số kiểm tra.
   - **Chức năng 2:** Nhập mã vận đơn và tên người nhận, sau đó gọi `receive()` để kiểm tra và nhận đơn.
   - **Chức năng 3:** Nhập nhiều mã, gọi `invalid_codes()` để lọc mã sai và tính số mã hợp lệ.
   - **Chức năng 4:** Hiển thị danh sách đơn đã nhận.
   - **Chức năng 5:** Đóng ca nhận hàng và kết thúc chương trình.
4. Nếu dữ liệu không hợp lệ, chương trình in thông báo lỗi và tiếp tục hiển thị menu.
5. Nếu người dùng chưa chọn thoát, chương trình tiếp tục vòng lặp menu.

### 2.2. Giả mã chương trình

```text
BẮT ĐẦU

Tạo danh sách đơn hàng mẫu

LẶP:
    Hiển thị menu chính
    Nhập lựa chọn

    NẾU lựa chọn = 1:
        Hiển thị menu kiểm tra
        NẾU chọn kiểm tra mã:
            Làm sạch và chuẩn hóa mã
            Kiểm tra định dạng
            Kiểm tra chữ số Luhn
            In kết quả
        NẾU chọn tính chữ số kiểm tra:
            Nhập 9 chữ số đầu
            Kiểm tra dữ liệu
            Tính chữ số kiểm tra
            In mã đầy đủ

    NẾU lựa chọn = 2:
        Nhập mã vận đơn và tên người nhận
        Kiểm tra và nhận đơn
        In kết quả hoặc thông báo lỗi

    NẾU lựa chọn = 3:
        Nhập danh sách mã
        Lọc các mã sai bằng đệ quy
        Tính số mã hợp lệ
        In kết quả

    NẾU lựa chọn = 4:
        Hiển thị danh sách đơn đã nhận

    NẾU lựa chọn = 5:
        In thông báo đóng ca
        THOÁT VÒNG LẶP

    NẾU lựa chọn không hợp lệ:
        In thông báo lỗi

KẾT THÚC
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean(text)` | `text == ""` thì trả về chuỗi rỗng | Lấy ký tự đầu, xử lý ký tự đó rồi gọi `clean(text[1:])` | Mỗi lần gọi bỏ đi một ký tự. Khi không còn ký tự, chuỗi trở thành rỗng |
| `luhn_sum(digits, double)` | `digits == ""` thì trả về `0` | Lấy chữ số cuối, kiểm tra có cần gấp đôi không, sau đó cộng với `luhn_sum(digits[:-1], not double)` | Mỗi lần gọi loại bỏ một chữ số cuối. Khi chuỗi hết chữ số, hàm trả về `0` |
| `invalid_codes(codes)` | `codes == []` thì trả về danh sách rỗng | Kiểm tra mã đầu tiên, tạo danh sách kết quả rồi nối với `invalid_codes(codes[1:])` | Mỗi lần gọi loại bỏ một phần tử đầu danh sách. Khi danh sách rỗng, hàm dừng |

### 3.1. Chạy tay `luhn_sum("8402193752", False)`

Hàm xử lý từ phải sang trái. Chữ số cuối cùng không gấp đôi, sau đó luân phiên gấp đôi và không gấp đôi.

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---:|---|---:|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có | 10 - 9 = 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có | 16 - 9 = 7 |
| **Tổng** | | | **40** |

Kết quả:

```python
luhn_sum("8402193752", False) == 40
```

Vì tổng bằng 40 và chia hết cho 10 nên mã `JT8402193752` hợp lệ.

### 3.2. Ví dụ tính chữ số kiểm tra

Với 9 chữ số đầu:

```text
260455901
```

Tính tổng Luhn với `double=True`, sau đó lấy chữ số kiểm tra:

```python
total = luhn_sum("260455901", True)
digit = (10 - total % 10) % 10
```

Kết quả:

```text
Chữ số kiểm tra: 9
Mã đầy đủ: JT2604559019
```

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

Trong hàm `clean(text)`, mỗi lần gọi đệ quy đều sử dụng:

```python
remaining = text[1:]
```

Trong Python, thao tác cắt chuỗi tạo ra một chuỗi mới và phải sao chép các ký tự còn lại.

Giả sử chuỗi ban đầu có `n` ký tự:

| Lần cắt | Số ký tự được sao chép |
|---|---:|
| Lần 1 | n - 1 |
| Lần 2 | n - 2 |
| Lần 3 | n - 3 |
| ... | ... |
| Lần cuối | 0 |

Tổng số ký tự được sao chép:

```text
(n - 1) + (n - 2) + ... + 2 + 1 + 0
```

Theo công thức tổng cấp số cộng:

```text
S = n(n - 1) / 2
```

Do đó:

- Chi phí chép chuỗi: O(n²).
- Độ sâu đệ quy: O(n).
- Độ phức tạp thời gian của `clean`: O(n²), do phải sao chép chuỗi ở mỗi lần cắt.

**Kết luận:** Mặc dù hàm `clean()` chỉ xử lý một ký tự ở mỗi tầng đệ quy, nhưng việc liên tục tạo chuỗi mới bằng `text[1:]` làm tổng chi phí tăng theo bậc hai. Đây là điểm cần lưu ý khi phân tích độ phức tạp của thuật toán đệ quy trong Python.
