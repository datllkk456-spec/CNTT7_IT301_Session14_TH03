# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| **Chức năng** | **Dữ liệu nhập (kiểu)** | **Kết quả in ra khi hợp lệ** | **Thông báo trong các bẫy** |
|---|---|---|---|
| Tạo đơn | Số điện thoại (str), danh sách thuốc (str) | `Tạo đơn thành công: DT0004` | `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; `Lỗi: Dòng thuốc sai dạng: <phần sai>`; `Lỗi: Thuốc lặp trong đơn: <MÃ>`; số lượng phải từ 1 đến 10 |
| Tra cứu danh sách đơn | Số điện thoại (str), lựa chọn `1` | `Các đơn: DT0001, DT0003` | `Lỗi: Khách <số> chưa có đơn`; lỗi số điện thoại không hợp lệ |
| Tra thuốc mua nhiều nhất | Số điện thoại (str), lựa chọn `2` | `Mua nhiều nhất: VITC (4)` | `Lỗi: Khách <số> chưa có đơn`; lỗi số điện thoại không hợp lệ |
| Hủy đơn | Mã đơn (str) | `Đã hủy đơn DT0001` | `Lỗi: Không có đơn <MÃ>` |
| Thoát | Lựa chọn `4` | `Đã thoát chương trình.` | Không có |

Các bẫy cần xử lý:
- Số điện thoại phải có đúng 10 chữ số và bắt đầu bằng `0`. Có thể nhập khoảng trắng ở đầu hoặc cuối.
- Dòng thuốc phải đúng dạng `MÃ x SỐ_LƯỢNG`, mã thuốc dài từ 2 đến 8 ký tự chữ hoặc số.
- Số lượng thuốc phải từ 1 đến 10.
- Không được nhập trùng mã thuốc trong cùng một đơn, không phân biệt chữ hoa và chữ thường.
- Khách chưa có đơn hoặc mã đơn không tồn tại phải báo lỗi, chương trình không bị dừng.
- Đơn không hợp lệ không được tạo mã mới.

## 2. Luồng chương trình

1. Khởi tạo sổ đơn bằng `make_book()`, gồm ba đơn mẫu của hai khách hàng.
2. Hiển thị menu chính và nhận lựa chọn từ người dùng.
3. Nếu chọn `1 - Tạo đơn`:
   - Nhập số điện thoại và danh sách thuốc.
   - Kiểm tra số điện thoại.
   - Phân tích danh sách thuốc, kiểm tra định dạng, số lượng và thuốc trùng.
   - Nếu hợp lệ, tạo mã đơn, lưu vào `orders` và cập nhật `by_phone`.
4. Nếu chọn `2 - Tra cứu theo khách`:
   - Nhập số điện thoại và lựa chọn chức năng phụ.
   - Chọn `1`: lấy danh sách mã đơn từ `by_phone`.
   - Chọn `2`: cộng tổng số lượng từng loại thuốc trong các đơn của khách, tìm thuốc có tổng số lượng lớn nhất.
   - Nếu bằng nhau, chọn thuốc xuất hiện trước.
5. Nếu chọn `3 - Hủy đơn`:
   - Nhập mã đơn.
   - Tìm đơn trong `orders`.
   - Nếu tồn tại, xóa đơn khỏi `orders` và xóa mã đơn khỏi danh sách tương ứng trong `by_phone`.
   - Nếu khách không còn đơn, xóa luôn khóa số điện thoại khỏi `by_phone`.
6. Nếu chọn `4 - Thoát`, kết thúc chương trình.
7. Nếu dữ liệu không hợp lệ, in thông báo lỗi và quay lại menu chính.

## 3. Hai dict sau từng thao tác

Ban đầu, `make_book()` tạo ba đơn mẫu:

| **Thao tác** | **orders** | **by_phone** |
|---|---|---|
| Khởi tạo | `DT0001: {phone: 0912345678, items: [(PARA, 2), (VITC, 1)]}`; `DT0002: {phone: 0987654321, items: [(AMOX, 1)]}`; `DT0003: {phone: 0912345678, items: [(VITC, 3)]}` | `0912345678: [DT0001, DT0003]`; `0987654321: [DT0002]` |
| Tạo đơn cho `0912345678`, thuốc `PARA x1` | Thêm `DT0004: {phone: 0912345678, items: [(PARA, 1)]}` | `0912345678: [DT0001, DT0003, DT0004]`; `0987654321: [DT0002]` |
| Hủy `DT0001` | Xóa `DT0001`, còn `DT0002`, `DT0003`, `DT0004` | `0912345678: [DT0003, DT0004]`; `0987654321: [DT0002]` |

Trong đó:
- `orders` lưu thông tin chi tiết của từng đơn theo mã đơn.
- `by_phone` lưu danh sách mã đơn theo số điện thoại khách hàng.
- Hai dict được cập nhật đồng thời khi tạo hoặc hủy đơn để dữ liệu luôn thống nhất.

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

### Thời điểm tạo mã đơn

Chỉ tạo mã đơn sau khi số điện thoại và toàn bộ danh sách thuốc đã được kiểm tra hợp lệ.

Ví dụ: nếu đơn nhập sai định dạng thuốc hoặc có thuốc trùng thì chương trình báo lỗi và không tăng `next`.

Cách làm này giúp mã đơn liên tục, không bị mất mã do đơn không hợp lệ.

### Big-O tra theo khách

- Tra danh sách đơn của khách: trung bình `O(1)` để lấy danh sách mã đơn từ `by_phone`.
- Lấy toàn bộ mã đơn của khách: `O(k)`, với `k` là số đơn của khách đó.
- Tìm thuốc mua nhiều nhất: `O(k × m)`, với `k` là số đơn của khách và `m` là số loại thuốc trung bình trong mỗi đơn.
- Không cần duyệt toàn bộ `n` đơn trong `orders` để tìm đơn của một khách.

Nhờ sử dụng `by_phone`, việc tra cứu chỉ xử lý các đơn thuộc khách cần tìm, thay vì duyệt toàn bộ sổ đơn.
