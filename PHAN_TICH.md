# PHÂN TÍCH LỖI – IT301 Session 05 Ex07

## 1. Chạy tay `pop(0)` của mã cũ

Ban đầu `_data = ["A", "B", "C"]`, `_size = 3`, `_capacity = 3`, `moves = 0`. Chỉ số 0 hợp lệ, `value = "A"`.

| Bước | Phép gán | `_data` | `_size` | `moves` |
|---|---|---|---:|---:|
| Ban đầu | — | `["A", "B", "C"]` | 3 | 0 |
| j = 0 | `_data[0] = _data[1]` | `["B", "B", "C"]` | 3 | 1 |
| j = 1 | `_data[1] = _data[2]` | `["B", "C", "C"]` | 3 | 2 |

Mã cũ trả về `"A"`, nhưng `items()` vẫn trả `["B", "C", "C"]`. Vòng dịch sang trái đã đúng chiều; lỗi là thiếu hai bước sau vòng lặp:

- Giảm `_size` đi 1.
- Gán `_data[_size] = None` sau khi giảm kích thước để bỏ tham chiếu thừa.

Sau khi sửa: `_data = ["B", "C", None]`, `_size = 2`, `moves = 2`, giá trị trả về `"A"`. Không thay đổi `_capacity` và không tính phép gán `None` là một lần dịch.

## 2. Vì sao `pop()` trả về Chè nhưng không xóa Chè?

Giỏ có 5 món nên chỉ số mặc định -1 được chuẩn hóa thành 4. `value = _data[4] = "Chè"`. Vòng lặp `range(4, 4)` rỗng, không có lần dịch nào. Mã cũ trả về `value` mà không giảm `_size` và không xóa tham chiếu tại ô 4. Do đó `items()` vẫn đọc đủ 5 món, bao gồm Chè. Mã đúng giảm `_size` xuống 4 và gán `_data[4] = None`; `moves` không tăng.

## 3. Chạy tay `remove("Trà đá")` của mã cũ

Sau hai lần `pop` lỗi, `_data = ["Trà đá", "Bánh mì", "Trà đá", "Chè", "Chè"]`, `_size = 5`, `moves = 4`, `checks = 0`.

| j | Kết quả so sánh / hành động | `_size` | `_data` sau vòng | `checks` tăng dần | `moves` tăng thêm trong remove |
|---:|---|---:|---|---:|---:|
| 0 | Khớp, gọi `pop(0)` | 5 | `["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"]` | 1 | 4 |
| 1 | Khớp, gọi `pop(1)` | 5 | `["Bánh mì", "Chè", "Chè", "Chè", "Chè"]` | 2 | 7 |
| 2 | Không khớp | 5 | `["Bánh mì", "Chè", "Chè", "Chè", "Chè"]` | 3 | 7 |
| 3 | Không khớp | 5 | `["Bánh mì", "Chè", "Chè", "Chè", "Chè"]` | 4 | 7 |
| 4 | Không khớp | 5 | `["Bánh mì", "Chè", "Chè", "Chè", "Chè"]` | 5 | 7 |

Vì sau `self.pop(j)` không có `return` hoặc `break`, vòng lặp tiếp tục duyệt, gặp và xóa cả ly trà đá thứ hai. Do `pop` cũng không giảm `_size`, các ô cuối lặp lại Chè. Tổng `moves` của giỏ lúc này là 4 + 7 = 11, `checks = 5`. Khi không tìm thấy món, mã cũ kết thúc hàm mà không báo lỗi.

## 4. Nếu chỉ sửa pop mà chưa sửa remove

Ví dụ giỏ `["Trà đá", "Trà đá", "Bánh mì"]`. Vòng `range(3)` được tạo khi `_size = 3`.

| j | Hành động | `_data` | `_size` |
|---:|---|---|---:|
| 0 | Khớp, pop đúng | `["Trà đá", "Bánh mì", None]` | 2 |
| 1 | So sánh Bánh mì, không khớp | `["Trà đá", "Bánh mì", None]` | 2 |
| 2 | So sánh None ở vùng không còn phần tử hợp lệ | `["Trà đá", "Bánh mì", None]` | 2 |

Ly trà đá thứ hai dồn lên chỉ số 0 nên bị bỏ qua khi j tăng lên 1. Kết quả của lần gọi này tình cờ đúng yêu cầu xóa một ly, nhưng vòng lặp vẫn so sánh thừa và đọc ngoài vùng logic. Với các món trùng không liền nhau (ví dụ `["Trà đá", "Bánh mì", "Trà đá"]`), nó có thể xóa nhiều lần. `range` không tự thay đổi theo `_size`. Nếu tìm `None`, việc so sánh với ô trống còn có thể dẫn đến `IndexError` khi gọi `pop` ở chỉ số ngoài vùng logic. Vì vậy cần `return` ngay sau lần xóa đầu tiên; đặt `raise ValueError("không tìm thấy món")` sau vòng lặp.

## 5. Số lượt so sánh và dịch, độ phức tạp

Giả sử giỏ có n >= 1 món, đếm phần tăng thêm của các bộ đếm trong một lần `remove` đã sửa, mỗi phép so sánh có chi phí O(1).

| Vị trí lần xuất hiện đầu tiên | `checks` | `moves` | Thời gian |
|---|---:|---:|---|
| Đầu (i = 0) | 1 | n - 1 | O(n) |
| Cuối (i = n - 1) | n | 0 | O(n) |
| Không có | n | 0 | O(n) |
| Bất kỳ i hợp lệ | i + 1 | n - i - 1 | O(n) |

Khi tìm thấy, tổng số lượt so sánh và dịch là n. Với n món, `remove` có thời gian Θ(n) cả tốt nhất và xấu nhất; giỏ rỗng báo lỗi ngay O(1). Bộ nhớ phụ O(1). `pop` có thời gian O(n) trong trường hợp xấu nhất (xóa đầu) và O(1) khi xóa cuối, bộ nhớ phụ O(1).

## 6. Bốn bộ dữ liệu thử

Các bộ đếm bắt đầu từ 0 cho từng ca thử độc lập.

| Giỏ ban đầu | Thao tác | Kết quả mong đợi | `checks` | `moves` |
|---|---|---|---:|---:|
| `["A"]` | `pop()` | Trả `"A"`, `items() == []`, `_size = 0`, `_data = [None]` | 0 | 0 |
| `[]` | `pop()` | `IndexError("Chỉ số ngoài phạm vi phần tử")`, giỏ không đổi | 0 | 0 |
| `["Trà đá", "Trà đá", "Bánh mì"]` | `remove("Trà đá")` | Trả `None`, giỏ `["Trà đá", "Bánh mì"]`, `_data = ["Trà đá", "Bánh mì", None]`, `_size = 2` | 1 | 2 |
| `["Phở bò", "Chè"]` | `remove("Cơm tấm")` | `ValueError("không tìm thấy món")`, giỏ không đổi | 2 | 0 |
