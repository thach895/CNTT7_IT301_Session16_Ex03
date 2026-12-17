
# PHÂN TÍCH VÀ THIẾT KẾ - AN KHANG PRESCRIPTION CLI

## 1. Phân tích yêu cầu

Chương trình quản lý đơn thuốc của Nhà thuốc An Khang.
Mỗi đơn có mã đơn tăng dần, số điện thoại khách hàng và danh sách thuốc.

Chương trình sử dụng hai dict để quản lý dữ liệu:
- `orders`: Lưu thông tin đơn thuốc theo mã đơn.
- `by_phone`: Lưu danh sách mã đơn theo số điện thoại khách hàng.

Ngoài ra, sử dụng set để kiểm tra thuốc bị trùng trong một đơn.

### 1.1. Chức năng 1 - Tạo đơn

**Input:**
- Số điện thoại khách hàng.
- Chuỗi thuốc, ví dụ: `PARA x2, VITC x1`.

**Output:**
- Thành công: Trả về mã đơn mới, ví dụ `DT0004`.
- Thất bại: Thông báo lỗi tương ứng.

**Các trường hợp kiểm tra:**

| Trường hợp | Kết quả |
|---|---|
| Số điện thoại hợp lệ, thuốc hợp lệ | Tạo đơn thành công |
| Số điện thoại sai định dạng | Báo lỗi số điện thoại |
| Dòng thuốc thiếu ký hiệu x | Báo lỗi dòng thuốc |
| Số lượng bằng 0 hoặc lớn hơn 10 | Báo lỗi dòng thuốc |
| Mã thuốc ít hơn 2 hoặc nhiều hơn 8 ký tự | Báo lỗi dòng thuốc |
| Mã thuốc có ký tự đặc biệt | Báo lỗi dòng thuốc |
| Hai thuốc trùng nhau, không phân biệt hoa thường | Báo lỗi thuốc lặp |
| Có dòng thuốc rỗng giữa hai dấu phẩy | Báo lỗi dòng thuốc |
| Dữ liệu sai | Không tăng mã đơn |

**Luồng xử lý:**
1. Bỏ khoảng trắng trong số điện thoại.
2. Kiểm tra số điện thoại gồm 10 chữ số và bắt đầu bằng 0.
3. Phân tích chuỗi thuốc.
4. Kiểm tra định dạng, số lượng và thuốc trùng.
5. Nếu tất cả dữ liệu hợp lệ, tạo mã đơn.
6. Lưu đơn vào `orders`.
7. Dùng `setdefault()` thêm mã đơn vào `by_phone`.
8. Tăng biến `next`.

### 1.2. Chức năng 2 - Tra cứu theo khách

**Input:** Số điện thoại khách hàng và lựa chọn chức năng tra cứu.

**Lựa chọn 1: Danh sách đơn**
- Output: Danh sách mã đơn theo thứ tự tạo.
- Nếu khách chưa có đơn: `Khách <số> chưa có đơn`.

**Lựa chọn 2: Thuốc mua nhiều nhất**
- Output: Mã thuốc và tổng số lượng đã mua.
- Cộng số lượng thuốc qua tất cả đơn của khách.
- Nếu nhiều thuốc có tổng số lượng bằng nhau, chọn thuốc xuất hiện trước.

**Luồng xử lý:**
1. Chuẩn hóa và kiểm tra số điện thoại.
2. Dùng `by_phone.get(phone)` để lấy danh sách mã đơn.
3. Nếu không có đơn, báo lỗi.
4. Nếu chọn danh sách đơn, trả về danh sách mã đơn.
5. Nếu chọn thuốc mua nhiều nhất, duyệt các đơn của khách và cộng số lượng từng thuốc bằng dict.
6. Tìm thuốc có tổng số lượng lớn nhất.

### 1.3. Chức năng 3 - Hủy đơn

**Input:** Mã đơn cần hủy.

**Output:**
- Thành công: Trả về số điện thoại của khách.
- Thất bại: `Không có đơn <MÃ>`.

**Luồng xử lý:**
1. Chuẩn hóa mã đơn thành chữ in hoa và bỏ khoảng trắng hai đầu.
2. Tìm đơn trong `orders`.
3. Nếu không tồn tại, báo lỗi.
4. Lấy số điện thoại của khách.
5. Xóa đơn khỏi `orders`.
6. Xóa mã đơn khỏi danh sách trong `by_phone`.
7. Nếu khách không còn đơn, xóa khóa của khách khỏi `by_phone`.

### 1.4. Chức năng 4 - Thoát

**Input:** Lựa chọn `4`.

**Output:** In số đơn còn lại và thông báo tạm biệt.

**Luồng xử lý:**
1. Đếm số đơn hiện còn trong `orders`.
2. In thông báo.
3. Kết thúc vòng lặp menu.

---

## 2. Thiết kế cấu trúc dữ liệu

Chương trình sử dụng hai dict chính.

### 2.1. Dict orders

Lưu thông tin đơn theo mã đơn.

Cấu trúc:

```python
orders = {
    "DT0001": {
        "phone": "0912345678",
        "items": [("PARA", 2), ("VITC", 1)]
    }
}
```

- Key: Mã đơn.
- Value: Số điện thoại và danh sách thuốc.

### 2.2. Dict by_phone

Lưu danh sách mã đơn theo số điện thoại.

Cấu trúc:

```python
by_phone = {
    "0912345678": ["DT0001", "DT0003"],
    "0987654321": ["DT0002"]
}
```

- Key: Số điện thoại khách.
- Value: Danh sách mã đơn theo thứ tự tạo.

Sử dụng `setdefault()` để thêm danh sách đơn cho khách:

```python
book["by_phone"].setdefault(phone, []).append(order_code)
```

Nếu khách chưa tồn tại, dict tự tạo một list rỗng trước khi thêm mã đơn.

---

## 3. Theo dõi hai dict qua màn hình mẫu

### 3.1. Sau khi khởi tạo sổ mẫu

Ba đơn được tạo lần lượt:

| Mã đơn | Khách hàng | Thuốc |
|---|---|---|
| DT0001 | 0912345678 | PARA x2, VITC x1 |
| DT0002 | 0987654321 | AMOX x1 |
| DT0003 | 0912345678 | VITC x3 |

**Dict orders:**

```python
{
    "DT0001": {
        "phone": "0912345678",
        "items": [("PARA", 2), ("VITC", 1)]
    },
    "DT0002": {
        "phone": "0987654321",
        "items": [("AMOX", 1)]
    },
    "DT0003": {
        "phone": "0912345678",
        "items": [("VITC", 3)]
    }
}
```

**Dict by_phone:**

```python
{
    "0912345678": ["DT0001", "DT0003"],
    "0987654321": ["DT0002"]
}
```

### 3.2. Tra cứu khách 0912345678

Chọn chức năng 2, sau đó chọn danh sách đơn.

Kết quả:

```text
Các đơn: DT0001, DT0003
```

Không có dữ liệu nào thay đổi.

Hai dict giữ nguyên như sau:

```python
orders = {
    "DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]},
    "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]},
    "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]}
}

by_phone = {
    "0912345678": ["DT0001", "DT0003"],
    "0987654321": ["DT0002"]
}
```

### 3.3. Tra cứu thuốc mua nhiều nhất

Khách 0912345678 có:
- PARA: 2.
- VITC: 1 + 3 = 4.

Kết quả:

```text
Mua nhiều nhất: VITC (4)
```

Hai dict không thay đổi.

### 3.4. Tạo đơn lỗi do thuốc trùng

Nhập:

```text
Số điện thoại: 0987654321
Thuốc: PARA x1, VITC x2, para x3
```

Sau khi chuyển mã thuốc thành chữ in hoa:
- PARA
- VITC
- PARA

Set `seen` phát hiện PARA đã xuất hiện.

Kết quả:

```text
Lỗi: Thuốc lặp trong đơn: PARA
```

Hai dict không thay đổi. Biến `next` vẫn bằng 4.

### 3.5. Tạo đơn lỗi do sai định dạng

Nhập:

```text
Số điện thoại: 0987654321
Thuốc: AMOX 2
```

Dòng thuốc thiếu ký hiệu `x`.

Kết quả:

```text
Lỗi: Dòng thuốc sai dạng: AMOX 2
```

Hai dict không thay đổi. Biến `next` vẫn bằng 4.

### 3.6. Tạo đơn thành công

Nhập:

```text
Số điện thoại: 0987 654 321
Thuốc: AMOX x2
```

Số điện thoại được bỏ khoảng trắng và trở thành `0987654321`.

Đơn mới có mã `DT0004`.

**Dict orders sau khi thêm:**

```python
{
    "DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]},
    "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]},
    "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]},
    "DT0004": {"phone": "0987654321", "items": [("AMOX", 2)]}
}
```

**Dict by_phone sau khi thêm:**

```python
{
    "0912345678": ["DT0001", "DT0003"],
    "0987654321": ["DT0002", "DT0004"]
}
```

Biến `next` tăng thành 5.

### 3.7. Tra cứu khách chưa có đơn

Nhập số điện thoại `0900000000`.

Kết quả:

```text
Lỗi: Khách 0900000000 chưa có đơn
```

Hai dict không thay đổi.

### 3.8. Hủy đơn DT0001

Hệ thống xóa DT0001 khỏi `orders` và xóa mã đơn này khỏi danh sách của khách.

**Dict orders sau khi hủy:**

```python
{
    "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]},
    "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]},
    "DT0004": {"phone": "0987654321", "items": [("AMOX", 2)]}
}
```

**Dict by_phone sau khi hủy:**

```python
{
    "0912345678": ["DT0003"],
    "0987654321": ["DT0002", "DT0004"]
}
```

### 3.9. Hủy lại đơn DT0009

Đơn không tồn tại.

Kết quả:

```text
Lỗi: Không có đơn DT0009
```

Hai dict không thay đổi.

---

## 4. Vì sao chỉ tạo mã đơn sau khi kiểm tra dữ liệu?

Nếu tăng `next` trước khi kiểm tra dữ liệu, mỗi lần nhập sai sẽ làm mã đơn bị nhảy.

Ví dụ:
- DT0001, DT0002, DT0003 đã tồn tại.
- Người dùng nhập đơn lỗi.
- Nếu cấp mã trước, `next` tăng thành 5.
- Đơn tiếp theo thành công sẽ nhận DT0005, bỏ mất DT0004.

Vì vậy, chương trình phải kiểm tra số điện thoại và toàn bộ dòng thuốc trước.

Chỉ khi dữ liệu hợp lệ mới:
1. Tạo mã đơn.
2. Lưu đơn.
3. Cập nhật danh sách đơn của khách.
4. Tăng `next`.

Nhờ đó mã đơn luôn liên tục và đơn lỗi không làm thay đổi dữ liệu.

---

## 5. Phân tích độ phức tạp Big-O

Ký hiệu:
- N: Tổng số đơn của toàn bộ nhà thuốc.
- K: Số đơn của một khách.
- M: Số dòng thuốc trong các đơn đang xử lý.

### 5.1. Tra cứu theo khách bằng dict

```python
order_codes = book["by_phone"].get(phone, [])
```

Tra cứu key trong dict có độ phức tạp trung bình O(1).

Việc lấy danh sách mã đơn của khách không cần duyệt toàn bộ N đơn.

Nếu cần trả về danh sách K mã đơn thì thời gian sao chép danh sách là O(K).

Vì vậy:
- Lấy danh sách khách: O(1) trung bình.
- Trả danh sách mã đơn: O(K).

### 5.2. Tra cứu bằng list cũ

Nếu lưu tất cả đơn trong một list và mỗi lần tìm khách phải duyệt toàn bộ list:

```python
for order in all_orders:
    if order["phone"] == phone:
        ...
```

Độ phức tạp là O(N).

Khi số đơn tăng lên 30.000, mỗi lần tra cứu có thể phải kiểm tra tới 30.000 đơn.

### 5.3. So sánh

| Cách lưu trữ | Độ phức tạp tra cứu |
|---|---|
| Duyệt list toàn bộ đơn | O(N) |
| Dict by_phone | O(1) trung bình để lấy danh sách |
| Dict by_phone và trả K mã đơn | O(K) |

Do đó, dùng dict giúp tra cứu nhanh hơn vì chỉ cần truy cập đúng khách hàng thay vì duyệt toàn bộ đơn.

### 5.4. Độ phức tạp các chức năng

| Chức năng | Độ phức tạp trung bình |
|---|---|
| parse_items | O(M) |
| add_order | O(M) |
| orders_of | O(K) do sao chép danh sách |
| top_medicine | O(M) |
| cancel_order | O(K) do xóa mã đơn khỏi list của khách |

Các thao tác dict và set thường có độ phức tạp O(1) trung bình.

---

## 6. Sử dụng set để phát hiện thuốc trùng

Trong `parse_items()`, chương trình sử dụng:

```python
seen = set()
```

Mỗi mã thuốc sau khi chuẩn hóa thành chữ in hoa sẽ được kiểm tra:

```python
if code in seen:
    raise ValueError(f"Thuốc lặp trong đơn: {code}")

seen.add(code)
```

Ví dụ:

```text
PARA x1, VITC x2, para x3
```

Sau khi chuẩn hóa:
- PARA
- VITC
- PARA

Set phát hiện PARA đã tồn tại nên từ chối đơn.

Việc kiểm tra phần tử trong set có độ phức tạp O(1) trung bình, giúp kiểm tra thuốc trùng hiệu quả.

---

## 7. Kết quả kiểm thử

Chạy lệnh:

```bash
python kiem_tra.py
```

Kết quả:

```text
ĐẠT      | Đọc dòng thuốc, lỗi dạng và thuốc lặp
ĐẠT      | Tạo đơn, đơn của khách, mã đơn không nhảy khi lỗi
ĐẠT      | Thuốc mua nhiều nhất, hủy đơn
ĐẠT      | 30.000 đơn, tra theo khách không duyệt toàn bộ đơn
ĐẠT      | Chạy thử main.py theo kịch bản phím

Kết quả: 5/5 mục đạt
```

Chương trình đáp ứng các yêu cầu:
- Kiểm tra số điện thoại và dữ liệu thuốc.
- Không cho phép thuốc trùng trong một đơn.
- Mã đơn không bị nhảy khi nhập sai.
- Tra cứu đơn theo khách bằng dict.
- Tính thuốc mua nhiều nhất và xử lý trường hợp bằng nhau.
- Hủy đơn và cập nhật đồng thời hai dict.
- Xử lý lỗi mà không làm chương trình dừng.
- Đáp ứng kiểm thử hiệu năng với 30.000 đơn và 3.000 lần tra cứu.
