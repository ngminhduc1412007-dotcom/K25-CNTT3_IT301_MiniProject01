# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Nguyễn Minh Đức
- **Lớp:** HN-CNTT3
- **Link repository:** HN-CNTT3_IT301_MiniProject01 (cập nhật URL GitHub sau khi đẩy bài)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Windows-10-10.0.26200-SP0 | Intel64 Family 6 Model 186 Stepping 2, GenuineIntel | Python 3.9.13

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue (danh sách liên kết đơn có head và tail) | enqueue O(1), dequeue O(1), size O(1) | Đảm bảo đúng thứ tự vào trước ra trước (FIFO) và lấy xe ở đầu hàng trong O(1) | list của Python với pop(0) vì pop(0) tốn O(n) do phải dịch chuyển phần tử |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue (hang_uu_tien, hang_thuong) kết hợp biến đếm _lien_tiep | goi_xe O(1), so_xe_cho O(1) | Tách riêng 2 mức ưu tiên giúp lấy đầu mỗi hàng O(1) và dễ kiểm soát ngưỡng 3 xe liên tiếp để không bỏ đói hàng thường | Trộn chung vào 1 list rồi tìm kiếm/sắp xếp lại vì tốn O(n) mỗi lần gọi xe |
| Xe rời hàng chờ (FR-07) | Duyệt tuần tự trên LinkedQueue bằng roi_hang | roi_hang O(n) | Xe rời hàng là thao tác ít xảy ra hơn gọi xe; duyệt nối lại con trỏ prev/curr đảm bảo cập nhật đúng head, tail | Dùng dict/set phụ trợ vì vi phạm ràng buộc C-03 và không giữ trực tiếp thứ tự liên kết |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list ds_lich kết hợp 2 LinkedStack (_lich_su, _lam_lai) | dat_lich O(1) (tính không trùng), hoan_tac với thao tác đặt O(1), thao tác huỷ O(n) | Stack hỗ trợ LIFO tự nhiên cho hoàn tác/làm lại và lưu kèm vị trí cũ khi huỷ | Chỉ lưu bản sao toàn bộ danh sách sau mỗi thao tác vì tốn O(n) bộ nhớ cho mỗi bước |
| Danh sách 5 xe vừa gọi (FR-06) | collections.deque(maxlen=5) | append O(1), đọc danh sách tối đa 5 phần tử O(1) | Tự động đẩy phần tử cũ nhất ra khi vượt quá 5 xe, giữ đúng thứ tự cũ trước mới sau | list thường vì phải tự cắt lát hoặc pop(0) thủ công mỗi lần thêm |
| Tính tiền theo bậc (FR-08) | Đệ quy tuyến tính trên danh sách các bậc BANG_GIA | tien_sac O(b) với b là số bậc giá (O(1) với bảng 3 bậc cố định) | Bảng giá chia bậc tự nhiên phù hợp phân rã đệ quy qua phần kWh còn lại và đáp ứng yêu cầu không dùng vòng lặp | Vòng lặp for/while vì vi phạm yêu cầu bắt buộc FR-08 |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chèn trực tiếp vào sau con trỏ tail và cập nhật tail, _size không cần duyệt. |
| LinkedQueue.dequeue | O(1) | Lấy giá trị ở head và dời head sang nút kế tiếp trong thời gian hằng số. |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phải duyệt qua toàn bộ n nút từ head tới tail để tìm biển số cần bỏ. |
| LichSac.huy_lich | O(n) | Kiểm tra tồn tại, tìm vị trí bằng index và pop tại vị trí giữa list đều tốn tối đa O(n). |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Phải dùng ds_lich.insert(vi_tri, bien_so) nên dịch chuyển tối đa n phần tử về bên phải. |
| TramSac.xe_den | O(n) | Cần chuyển và duyệt danh sách cả hai hàng chờ bằng to_list() để kiểm tra trùng biển số trong O(n). |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, biến đếm _lien_tiep, dequeue ở đầu một trong hai hàng và append vào deque cố định 5 phần tử. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 345.5 | 4.5 | 0.4
40000 | 1390.2 | 8.3 | 0.8
80000 | 3872.0 | 23.1 | 1.7
```

Nhận xét: khi n gấp đôi, thời gian của list.pop(0) tăng khoảng 3 đến 4 lần (từ 345.5 ms lên 1390.2 ms rồi 3872.0 ms) vì mỗi lần lấy đầu mảng đều phải dồn các phần tử còn lại nên tổng thời gian lấy hết n phần tử là O(n^2). Trong khi đó, thời gian của LinkedQueue.dequeue và deque.popleft đều tăng xấp xỉ 2 lần khi n gấp đôi (từ 4.5 -> 8.3 -> 23.1 ms và 0.4 -> 0.8 -> 1.7 ms) đúng với độ phức tạp tuyến tính O(n) cho n thao tác O(1). Kết luận: tuyệt đối không dùng list.pop(0) làm hàng đợi cho VoltGo; nên dùng LinkedQueue theo chuẩn bài học hoặc collections.deque trong sản phẩm thực tế vì deque cài đặt bằng C nên nhanh hơn khoảng 10 lần so với nút Python thuần.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt đúng 1 lần qua toàn bộ ds_phien để cộng dồn kwh và không làm thay đổi danh sách gốc. |
| ai_bo_phien_xong | Sai | O(n^2) | Gọi ds_phien.remove(phien) ngay trong vòng lặp for nên vừa làm biến đổi danh sách gốc, vừa làm lệch chỉ số dẫn đến bỏ sót các phiên có trang_thai bằng "xong" đứng liền nhau. |
| ai_dem_luot | Đúng kết quả nhưng kém hiệu năng | O(n^2) | Tạo danh sách kiểm tra trùng lặp và gọi ds_bien_so.count(bs) bên trong vòng lặp for nên mỗi phần tử đều quét lại cả danh sách. |
