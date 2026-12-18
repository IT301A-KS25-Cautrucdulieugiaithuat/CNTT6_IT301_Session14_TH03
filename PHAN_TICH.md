# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tạo đơn | phone_text (str), items_text (str) | Đã tạo đơn DTxxxx. | Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; Lỗi: Dòng thuốc sai dạng: <phần sai>; Lỗi: Thuốc lặp trong đơn: <MÃ> |
| 2. Tra cứu theo khách (1. Danh sách đơn) | phone_text (str), lựa chọn phụ 1 | Các đơn: DTxxxx, ... | Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; Lỗi: Khách <số> chưa có đơn |
| 2. Tra cứu theo khách (2. Thuốc mua nhiều nhất) | phone_text (str), lựa chọn phụ 2 | Mua nhiều nhất: <MÃ> (<TỔNG>) | Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; Lỗi: Khách <số> chưa có đơn; Lựa chọn không hợp lệ. |
| 3. Hủy đơn | order_text (str) | Đã hủy đơn của khách <số>. | Lỗi: Không có đơn <MÃ> |
| 4. Thoát | Lựa chọn 4 | Đang lưu <N> đơn. Tạm biệt! | Nhập khác 1-4: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình

1. Khởi tạo sổ đơn mẫu book = make_book() gồm orders, by_phone, next.
2. Lặp vô hạn:
   - In menu chính (show_menu()) và đọc choice.
   - Nếu choice == "1": nhập số điện thoại và chuỗi thuốc, gọi add_order(book, phone, items) trong try...except ValueError.
   - Nếu choice == "2": nhập số điện thoại và lựa chọn phụ (1 hoặc 2).
     - 1: gọi orders_of(book, phone) và in danh sách mã đơn cách nhau bởi dấu phẩy.
     - 2: gọi top_medicine(book, phone) và in thuốc mua nhiều nhất kèm tổng số lượng.
     - Khác 1/2: in Lựa chọn không hợp lệ.
   - Nếu choice == "3": nhập mã đơn, gọi cancel_order(book, order_id) trong try...except ValueError.
   - Nếu choice == "4": in Đang lưu <số đơn> đơn. Tạm biệt! và thoát vòng lặp.
   - Các trường hợp khác: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.

## 3. Hai dict sau từng thao tác

| Thao tác | orders | by_phone |
|---|---|---|
| Sau make_book() | {"DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]}, "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]}, "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]}} | {"0912345678": ["DT0001", "DT0003"], "0987654321": ["DT0002"]} |
| Tra cứu 0912345678 (1. Danh sách đơn) | Không đổi | Không đổi |
| Tra cứu 0912345678 (2. Thuốc mua nhiều nhất) | Không đổi | Không đổi |
| Tạo đơn lỗi 0987654321, PARA x1, VITC x2, para x3 | Không đổi (next vẫn là 4) | Không đổi |
| Tạo đơn lỗi 0987654321, AMOX 2 | Không đổi (next vẫn là 4) | Không đổi |
| Tạo đơn hợp lệ 0987 654 321, AMOX x2 | Thêm "DT0004": {"phone": "0987654321", "items": [("AMOX", 2)]} (next thành 5) | "0987654321": ["DT0002", "DT0004"] |
| Hủy đơn dt0001 | Xóa "DT0001" | "0912345678": ["DT0003"] |
| Hủy đơn lỗi DT0009 | Không đổi | Không đổi |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

- Vì sao tạo mã đơn sau khi đã kiểm tra xong dữ liệu: Nếu tăng book["next"] trước khi gọi _normalize_phone() và parse_items(), khi dữ liệu sai và phát sinh ValueError, bộ đếm next đã bị tăng lên gây khuyết/nhảy mã đơn (ví dụ từ DT0003 nhảy thẳng lên DT0005). Kiểm tra xong mới cấp mã và tăng next đảm bảo mã đơn luôn liên tục.
- So sánh Big-O tra đơn theo khách:
  - Dùng dict by_phone: trung bình O(1) để lấy danh sách mã đơn của một khách (không phải duyệt toàn bộ đơn của cả chuỗi nhà thuốc).
  - Dùng list duyệt toàn bộ: O(N) với N là tổng số đơn hàng (chậm hơn rất nhiều khi có 30.000 đơn và 3.000 lần tra cứu).