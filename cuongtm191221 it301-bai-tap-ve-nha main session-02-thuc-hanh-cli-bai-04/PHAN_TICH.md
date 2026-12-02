# Phân tích và thiết kế: Bảng doanh số TGDĐ

## 1. Input / Output     

## 2. Luồng chương trình

1. Khởi tạo danh sách nhân viên bằng `make_staff()`. Hàm tạo bản sao dữ liệu mẫu để thao tác không làm thay đổi dữ liệu gốc.
2. Hiển thị menu chính và nhận lựa chọn từ người dùng.
3. Dựa vào lựa chọn, chương trình chuyển đến menu chức năng tương ứng:
   - Chức năng 1: Xem bảng doanh số ban đầu hoặc xem bảng xếp hạng.
   - Chức năng 2: Cập nhật doanh số hoặc xóa nhân viên.
   - Chức năng 3: Tìm nhân viên theo mã.
   - Chức năng 4: Thống kê KPI hoặc thống kê doanh số trung bình, cao nhất, thấp nhất.
   - Chức năng 5: Thoát chương trình.
4. Trong mỗi chức năng, kiểm tra dữ liệu nhập và xử lý ngoại lệ bằng `try/except` nếu có lỗi.
5. Sau mỗi thao tác, quay lại menu chính để tiếp tục chương trình.
6. Khi danh sách nhân viên rỗng, các chức năng xem bảng và thống kê phải kiểm tra danh sách trước khi xử lý và in `Chưa có nhân viên nào.`.
7. Khi người dùng chọn thoát, in `Đã chốt bảng doanh số. Tạm biệt!` và kết thúc chương trình.

## 3. Xếp hạng: `sort()` hay `sorted()`?

Sử dụng `sorted()` vì hàm này tạo ra một danh sách mới đã được sắp xếp, không làm thay đổi thứ tự của danh sách nhân viên ban đầu.

```python
return sorted(staff, key=lambda employee: employee[2], reverse=True)
```

- `key=lambda employee: employee[2]`: Lấy doanh số làm tiêu chí sắp xếp.
- `reverse=True`: Sắp xếp theo thứ tự giảm dần.
- Khi hai nhân viên có doanh số bằng nhau, `sorted()` giữ nguyên thứ tự tương đối ban đầu của họ.

Độ phức tạp:

- Thời gian: O(n log n).
- Bộ nhớ phụ: O(n) do tạo danh sách kết quả mới.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách                      | Big-O thời gian | Bộ nhớ phụ                                          |
| ------------------------- | --------------- | --------------------------------------------------- |
| Một lượt duyệt            | O(n)            | O(1) nếu duyệt bằng chỉ số, không tạo danh sách phụ |
| Sắp xếp rồi lấy đầu, cuối | O(n log n)      | O(n) nếu dùng `sorted()`                            |

**Giải thích:**

- Một lượt duyệt: Khởi tạo nhân viên cao nhất và thấp nhất bằng nhân viên đầu tiên. Sau đó duyệt từng nhân viên còn lại, so sánh doanh số để cập nhật hai vị trí. Mỗi nhân viên chỉ được xét một lần.
- Sắp xếp rồi lấy đầu, cuối: Sắp xếp toàn bộ danh sách theo doanh số, sau đó lấy nhân viên đầu tiên và cuối cùng. Cách này tốn thời gian hơn vì phải sắp xếp cả danh sách trong khi chỉ cần tìm hai giá trị cực trị.

**Kết luận:** Nên sử dụng phương pháp một lượt duyệt vì có độ phức tạp thời gian O(n), bộ nhớ phụ O(1), phù hợp hơn khi chỉ cần tìm nhân viên có doanh số cao nhất và thấp nhất.

**Lưu ý khi cài đặt:** Trong hàm `best_and_worst()`, nên dùng `for index in range(1, len(staff))` thay cho `for i in staff[1:]`. Cách duyệt bằng chỉ số không tạo danh sách con, giúp bộ nhớ phụ đạt O(1).
