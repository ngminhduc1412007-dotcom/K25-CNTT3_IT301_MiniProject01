# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (local session) | Hội thoại cục bộ trong IDE (chưa có URL chia sẻ trực tuyến) | Hỗ trợ rà soát yêu cầu Phần 2 (FR-05 đến FR-11), viết benchmark và kiểm thử các ca biên |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | [{"kwh": 10}, {"kwh": 25}] trả về 35; [] trả về 0 | Logic đúng yêu cầu, chạy tuyến tính O(n) và không làm thay đổi dữ liệu gốc. |
| ai_bo_phien_xong | Sửa (viết lại thành bo_phien_xong) | Với 2 phần tử "xong" đứng liên tiếp ở vị trí 0 và 1: ai_bo_phien_xong bỏ sót phần tử thứ 2 và xoá nhầm trên list truyền vào | Dùng remove() trong khi duyệt gây lỗi nhảy phần tử và làm hỏng danh sách đầu vào; bản sửa tạo list mới O(n). |
| ai_dem_luot | Loại bỏ / viết lại nếu dữ liệu lớn | Với 20.000 biển số lặp lại, count() chạy lại toàn bộ list cho từng phần tử dẫn tới thời gian tăng bậc hai O(n^2) | Kết quả đúng nhưng không đạt hiệu năng O(n) khi số lượng lượt sạc trong ngày lớn. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Sai khác thông báo CLI ở chức năng 7 và 8 (main.py):** Ban đầu thông báo được viết là "Đã hoàn tác thao tác với <biển số>." và "Đã làm lại thao tác với <biển số>.". Khi chạy pytest cho test_chuong_trinh_menu trong test_cong_khai.py, kiểm thử báo lỗi vì chuỗi chuẩn theo SRS mục 3.2 phải dùng chữ "của" ("Đã hoàn tác thao tác của <biển số>."). Sau khi đối chiếu lại DE_BAI.md và sửa lại câu chữ, toàn bộ 19/19 test đều xanh.
- **Các trường hợp biên đã dùng để kiểm chứng thêm trong test_cua_toi.py:**
  1. Giá trị pin truyền kiểu boolean True (trong Python bool kế thừa int nên isinstance(True, int) trả True) hoặc chuỗi thập phân "12.5", số âm "-1", "101" -> phải chặn riêng để báo đúng ValueError("Pin phải là số nguyên từ 0 đến 100").
  2. Biển số nhập chữ thường có khoảng trắng ở đầu/cuối như " 30a-123.45 " lặp lại với "30A-123.45" -> chuẩn hoá trước khi kiểm tra trùng trong cả hai hàng chờ.
  3. Hai phiên có trang_thai bằng "xong" đứng sát nhau khi kiểm thử bo_phien_xong -> xác nhận danh sách gốc giữ nguyên toàn vẹn và cả hai phiên "xong" đều được lọc bỏ.
