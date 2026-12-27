# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh sách | Chọn 1 | Danh sách được xếp ưu tiên bằng số thứ tự | Không có |
| Thêm hành khách | Mã, tên, hạng, điểm, giờ | `Đã thêm <mã>`; thêm vào cuối danh sách gốc | Mã sai, trùng, tên rỗng, hạng, điểm, giờ sai |
| Cấp ghế | Số ghế chuỗi | `Được nâng hạng`, danh sách người cấp, `Còn n hành khách chờ` | Ghế ngoài 1 đến n, danh sách rỗng |
| Thoát | Chọn 4 | `Tạm biệt!` | Lựa chọn menu sai |

## 2. Luồng chương trình

`check_tier` chuẩn hóa hoa thường và khoảng trắng. `add_passenger` kiểm tra mã, trùng mã, tên, hạng, điểm, giờ theo đúng thứ tự rồi thêm vào cuối. `priority_list` chỉ trả bản sao đã sắp xếp. `upgrade` chọn k người theo bản sao ưu tiên và xóa mã tương ứng khỏi danh sách gốc; danh sách còn lại giữ thứ tự đăng ký.

## 3. Khóa tuple, chạy tay

Khóa: `(TIER_RANK[hạng], -points, check_in, code)`. Python so tăng dần từng phần; hạng nhỏ trước, điểm âm lớn hơn với điểm cao đứng trước, giờ nhỏ đứng trước, mã nhỏ đứng cuối để hòa.

Khóa mẫu:

- VN1001: `(3,-52000,06:40,VN1001)`
- VN1002: `(1,-88000,06:55,VN1002)`
- VN1003: `(0,-150000,07:20,VN1003)`
- VN1004: `(1,-88000,06:30,VN1004)`
- VN1005: `(2,-61000,06:10,VN1005)`
- VN1006: `(4,0,06:05,VN1006)`
- VN1007: `(1,-120000,07:05,VN1007)`

Thứ tự kết quả: VN1003, VN1007, VN1004, VN1002, VN1005, VN1001, VN1006.

## 4. Hai cách làm sai và kết quả sai

So tên hạng bằng chuỗi: thứ tự chữ cái sai có thể đặt Bạc trước Bạch kim và Thường trước Vàng. `reverse=True` trên `(hạng, điểm, giờ)` đảo toàn bộ tuple, làm giờ check-in muộn trước và hạng Thường trước Bạch kim. Không dùng reverse: dùng số hạng tăng dần, đổi dấu điểm, giờ giữ tăng dần.

## 5. Big-O

`TIER_RANK` tra dict trung bình O(1). `priority_list` tạo khóa n phần tử và sorted trong O(n log n), bộ nhớ O(n). `upgrade` gọi `priority_list` O(n log n), tạo set/xét n phần tử O(n); tổng O(n log n). Xóa bằng slice trong chỗ giữ thứ tự đăng ký.
