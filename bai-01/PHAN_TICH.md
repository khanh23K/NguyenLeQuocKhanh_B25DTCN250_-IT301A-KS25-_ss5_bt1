# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|Chức năng 1 — Xem lịch sử và điểm. | ko có  | danh sách hóa đơn | danh sách không có hóa đơn nào |
| Chức năng 2 — Thêm hóa đơn. | String | in ra hóa đơn đã thêm thành công | ko đc để truống, Số tiền ngoài 1.000–5.000.000 hoặc không phải số nguyên: Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000 |
| Chức năng 3 — Đếm hóa đơn lớn. | String | Có <k> hóa đơn từ <ngưỡng> trở lên. | ko đc để truống, ngưỡng không phải số nguyên dương: Lỗi: Ngưỡng phải là số nguyên dương.  |
| Chức năng 4 — Hóa đơn lớn nhất. | ko có | Hóa đơn lớn nhất: <tiền> | Được 0 điểm; đúng 10.000đ được 1 điểm. |
| Chức năng 5 — Thoát. | String | In Cảm ơn quý khách. Hẹn gặp lại! | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |
## 2. Luồng chương trình
luồng của chương trình là: đầu tiên là khởi động, sau đó tạo danh sách, tiếp theo in tiêu đề và cách chức năng có trong Menu chính , sau đó người dùng nhập các chúc năng muốn sử dụng, cuối cùng là kiểm tra lựa chọn có hợp lệ không và lựa chọn khi nhập đúng từng chúc năng.
## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | if(bills == []) trả về là 0 | (bills[0] // 10000) + total_points(bills[1:])|  |
| count_big | if(bills == []) trả về là 0 | (1 nếu bills[0] >= threshold else 0) + count_big(bills[1:], threshold) | |
| largest | if(bills == []) trả về là None | rest = largest(bills[1:]), rồi so sánh trực tiếp bills[0] với rest để trả về số lớn hơn. | |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

## 4. Hội viên có 5.000 hóa đơn
