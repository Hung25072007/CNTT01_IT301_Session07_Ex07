# PHÂN TÍCH LỖI – GỘP DANH SÁCH PHÁT ZING MP3

## 1. Hai danh sách sau lệnh nối trực tiếp

Ban đầu:

```text
mine:   ZM001 -> ZM002 -> ZM003 -> None
shared: ZM003 -> ZM004 -> ZM005 -> None
```

Sau lệnh:

```python
target.tail.next = source.head
```

Hai danh sách trở thành:

```text
mine:
ZM001 -> ZM002 -> ZM003 -> ZM003 -> ZM004 -> ZM005 -> None
                         ^
                         |
shared:                  ZM003 -> ZM004 -> ZM005 -> None
```

Node ZM003 thứ hai, ZM004 và ZM005 thuộc phần liên kết của `shared`, nhưng đồng thời cũng được `mine` truy cập thông qua node ZM003 đầu tiên.

Do đó, hai danh sách đang dùng chung các node.

## 2. Vì sao ZM006 xuất hiện trong danh sách của tôi?

Khi bạn bè gọi:

```python
shared.add_last("ZM006")
```

Phương thức `add_last()` nối node ZM006 vào cuối node ZM005.

Vì mine và shared đang dùng chung các node ZM003 thứ hai, ZM004 và ZM005 nên đường liên kết đến ZM006 cũng được mine nhìn thấy.

Đây là lỗi chia sẻ tham chiếu giữa hai danh sách.

## 3. Điều gì xảy ra khi mine.add_last("ZM007")?

Sau lệnh nối trực tiếp:

```python
mine.tail
```

Vẫn trỏ đến node ZM003 đầu tiên của danh sách mine, không phải node ZM005.

Khi gọi:

```python
mine.add_last("ZM007")
```

Phương thức `add_last()` nối node ZM007 vào `mine.tail.next`.

Liên kết cũ từ ZM003 đầu tiên đến ZM003 thứ hai bị ghi đè.

Kết quả:

```text
mine:
ZM001 -> ZM002 -> ZM003 -> ZM007 -> None

shared:
ZM003 -> ZM004 -> ZM005 -> ZM006 -> None
```

Ba node ZM003 thứ hai, ZM004 và ZM005 không còn xuất hiện khi duyệt mine, nhưng vẫn tồn tại trong shared.

Điều này cho thấy việc dùng chung node có thể khiến thao tác trên một danh sách làm thay đổi cấu trúc danh sách còn lại.

## 4. Cách gộp đúng hai danh sách

Không nối trực tiếp các node của source vào target.

Cần duyệt từng node của source và sử dụng:

```python
target.add_last(current.value)
```

Phương thức `add_last()` tạo node mới và tự cập nhật `tail`, `size`.

Nhờ đó, hai danh sách không dùng chung node.

## 5. Kiểm tra bài hát trùng

Sử dụng phương thức có sẵn:

```python
target.find(current.value)
```

- Nếu kết quả là `None`: bài hát chưa có trong target, được phép thêm.
- Nếu tìm thấy node: bài hát đã tồn tại, bỏ qua.

Chỉ tăng biến đếm sau khi thêm thành công:

```python
target.add_last(current.value)
count += 1
```

Như vậy, hàm trả về chính xác số bài hát mới được thêm.

## 6. Xử lý danh sách đích rỗng

Mã cũ báo lỗi:

```python
target.tail.next = source.head
```

Vì khi target rỗng:

```python
target.tail is None
```

Nên không thể truy cập thuộc tính `next` của `None`.

Cách mới sử dụng `add_last()` nên không cần xử lý riêng trường hợp target rỗng.

Phương thức này tự xử lý việc khởi tạo `head`, `tail` và cập nhật `size`.

## 7. Phân tích độ phức tạp

Gọi:

- n: số bài hát ban đầu trong target.
- m: số bài hát trong source.

Cách nối trực tiếp có độ phức tạp O(1), nhưng không đáp ứng yêu cầu nghiệp vụ.

Cách làm mới:

- Duyệt source: O(m).
- Mỗi lần gọi `find()` phải tìm kiếm trong target: O(n + m) trong trường hợp xấu nhất.
- Mỗi lần gọi `add_last()` tốn O(1).

Tổng độ phức tạp thời gian trong trường hợp xấu nhất:

**O(m(n + m))**.

Phần tốn thời gian nhất là tìm kiếm bài hát bằng `find()`, vì phải duyệt danh sách target để kiểm tra trùng cho từng bài hát nguồn.

Bộ nhớ phụ: O(1), không tính các node mới được thêm vào target.

## 8. Khi nào nối trực tiếp hai danh sách được chấp nhận?

Nối trực tiếp có thể chấp nhận khi thực hiện thao tác chuyển quyền sở hữu toàn bộ node từ danh sách nguồn sang danh sách đích.

Điều kiện:

- Hai danh sách không cần độc lập sau khi nối.
- Không cần kiểm tra bài hát trùng.
- Cập nhật đúng `head`, `tail`, `size`.
- Danh sách nguồn phải được đặt lại về trạng thái rỗng để tránh cùng quản lý các node.

Trong bài toán Zing MP3, hai danh sách phải độc lập và source phải giữ nguyên nên không được sử dụng cách nối trực tiếp.
