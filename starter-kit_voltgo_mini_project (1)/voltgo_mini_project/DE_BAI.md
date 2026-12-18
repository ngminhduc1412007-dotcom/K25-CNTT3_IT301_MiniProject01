# Session 11 – Mini project 1: VoltGo Station – Hệ thống điều phối trạm sạc xe điện

**ĐẶC TẢ YÊU CẦU PHẦN MỀM – VOLTGO STATION** Hệ thống điều phối trạm sạc xe điện – Phiên bản 1.0. Mã nguồn khởi đầu (starter-kit) ở phần Tài liệu đính kèm bên dưới.

| Thông tin | Nội dung |
| :--- | :--- |
| Dự án | Mini project 01 – Cấu trúc dữ liệu và giải thuật (IT301) |
| Loại tài liệu | Software Requirements Specification (SRS) |
| Người thực hiện | Cá nhân sinh viên |
| Mã nguồn khởi đầu | [starter-kit_voltgo_mini_project.zip](https://drive.google.com/file/d/1rS3h0vpBOkPjWV_-yHLI4U5JfzIgeWC4/view?usp=sharing) |

---

## 1. Giới thiệu

### 1.1 Mục đích

Tài liệu mô tả yêu cầu của VoltGo Station, chương trình dòng lệnh giúp nhân viên trạm sạc xếp hàng xe chờ, gọi xe vào trụ sạc, quản lý lịch sạc đặt trước và tính tiền sạc. Tài liệu dành cho người phát triển (sinh viên) và người nghiệm thu (giảng viên).

### 1.2 Phạm vi

* **Trong phạm vi:** hàng chờ hai mức ưu tiên, lịch sạc có Hoàn tác/Làm lại, tính tiền theo bậc, đo hiệu năng hàng đợi, giao diện menu dòng lệnh.
* **Ngoài phạm vi:** lưu trữ ra file hoặc cơ sở dữ liệu, giao diện đồ hoạ, nhiều trạm, thanh toán thật.

### 1.3 Thuật ngữ

| Thuật ngữ | Định nghĩa |
| :--- | :--- |
| Hàng ưu tiên / hàng thường | Hàng chờ của xe có pin dưới 20% / từ 20% trở lên |
| Gọi xe | Lấy một xe khỏi hàng chờ để vào trụ sạc |
| Lịch sạc | Danh sách biển số đặt lượt sạc trong ngày, theo thứ tự lượt |
| Biển số hợp lệ | Dạng 2 chữ số, 1 chữ cái, "-", 3 chữ số, ".", 2 chữ số; ví dụ `51K-123.45` |
| AI-0 / AI-1 / AI-2 | Không dùng AI / được dùng AI, có nhật ký / phản biện mã do AI viết sẵn |

---

## 2. Mô tả tổng quan

### 2.1 Bối cảnh sản phẩm

Chuỗi trạm sạc VoltGo đang ghi hàng chờ bằng giấy. Giờ cao điểm, xe gần hết pin chờ quá lâu; còn ưu tiên tuyệt đối xe pin yếu thì xe thường bị bỏ quên. VoltGo Station thay sổ giấy bằng một chương trình chạy trên máy tính của trạm.

### 2.2 Kiến trúc

| Module | Trách nhiệm | Mức AI |
| :--- | :--- | :--- |
| `ctdl.py` | Thư viện hàng đợi, ngăn xếp tự cài (FR-01, FR-02) | AI-0 |
| `lich_sac.py` | Lịch sạc, Hoàn tác, Làm lại (FR-03) | AI-0 |
| `test_cua_toi.py` | Kiểm thử thư viện và lịch sạc (FR-04) | AI-0 |
| `tram_sac.py` | Xếp hàng, gọi xe, xe rời hàng (FR-05 – FR-07) | AI-1 |
| `tien_sac.py` | Tính tiền theo bậc (FR-08) | AI-1 |
| `do_hieu_nang.py` | Đo hiệu năng hàng đợi (FR-09) | AI-1 |
| `main.py` | Giao diện menu (FR-10) | AI-1 |
| `ai_thong_ke.py` | Báo cáo cuối ngày do AI viết, cần phản biện (FR-11) | AI-2 |

### 2.3 Người dùng

Nhân viên trạm sạc: thao tác qua menu, nhập biển số, phần trăm pin, số kWh; không cần kiến thức lập trình.

### 2.4 Ràng buộc thiết kế

* **C-01:** Python 3.10 trở lên, chỉ thư viện chuẩn (pytest dùng cho kiểm thử).
* **C-02:** `LinkedQueue`, `LinkedStack` lưu dữ liệu bằng các `Node` nối nhau, không dùng list hay `deque` bên trong.
* **C-03:** Không dùng `dict`, `set` làm công cụ tra cứu nhanh.
* **C-04:** Giữ nguyên tên file, lớp, hàm, tham số, thuộc tính và các hàm ghi "Có sẵn" trong mã khởi đầu; chỉ viết mã tại `# HOAN_THIEN`.
* **C-05:** Hàm nghiệp vụ không gọi `input()`, `print()`; báo lỗi bằng `ValueError` / `IndexError` với đúng thông báo của tài liệu.
* **C-06:** Test dùng `assert`; kiểm tra ngoại lệ bằng try/except (không dùng `pytest.raises`).

---

## 3. Yêu cầu cụ thể

### 3.1 Yêu cầu chức năng

**Nhóm A – Thư viện và lịch sạc (AI-0)**

* **FR-01:** `LinkedQueue` (`head`, `tail`, `_size`; có sẵn `is_empty`, `peek`, `to_list`): `enqueue(value)` thêm cuối O(1); `dequeue()` lấy đầu O(1), rỗng báo `IndexError("hàng đợi rỗng")`, lấy phần tử cuối thì `head` = `tail` = `None`; `size()` O(1); `roi_hang(value)` bỏ node đầu tiên có giá trị value, trả True/False, giữ đúng `head`, `tail`, `_size` ở mọi vị trí (đầu, giữa, cuối, duy nhất).
* **FR-02:** `LinkedStack` (`head` là đỉnh, `_size`; có sẵn `is_empty`): `push`, `pop`, `peek`, `size`, `clear` đều O(1); `pop`, `peek` khi rỗng báo `IndexError("ngăn xếp rỗng")`.
* **FR-03:** `LichSac` (`ds_lich`, hai `LinkedStack` là `_lich_su` và `_lam_lai`): `dat_lich(bien_so)` thêm cuối, ghi `("dat", bien_so)`, trùng báo `ValueError("Xe đã có lịch sạc")`; `huy_lich(bien_so)` bỏ biển số, ghi `("huy", bien_so, vi_tri)`, trả True/False; `hoan_tac()` đưa `ds_lich` về trước thao tác gần nhất, đẩy thao tác sang `_lam_lai`, trả biển số hoặc None; `lam_lai()` làm lại thao tác vừa hoàn tác, ghi lại vào `_lich_su`, trả biển số hoặc None. Mọi thao tác mới thành công làm mất các thao tác chờ làm lại.
* **FR-04:** Bộ test `test_cua_toi.py` có ít nhất 6 hàm test cho FR-01 – FR-03, tập trung vào trường hợp biên (rỗng, một phần tử, lấy hết rồi thêm lại, phần tử ở đầu/cuối, thao tác mới sau hoàn tác).

**Nhóm B – Ứng dụng trạm sạc (AI-1, AI-2)**

* **FR-05:** `TramSac.xe_den(bien_so_text, pin_text)`: chuẩn hoá biển số bằng `chuan_hoa_bien_so` (có sẵn; sai báo `ValueError("Biển số không hợp lệ")`); pin là số nguyên 0–100, sai báo `ValueError("Pin phải là số nguyên từ 0 đến 100")`; xe đã có ở một trong hai hàng báo `ValueError("Xe đã có trong hàng chờ")`; pin dưới 20 vào cuối hàng ưu tiên, trả `("uu_tien", bien_so)`, còn lại vào cuối hàng thường, trả `("thuong", bien_so)`.
* **FR-06:** `TramSac.goi_xe()`: gọi xe ở hàng ưu tiên trước, trừ khi đã gọi 3 xe ưu tiên liên tiếp và hàng thường có xe thì gọi 1 xe thường (đếm lại từ 0). Mỗi hàng vào trước ra trước. Xe được gọi lưu vào `gan_day` (deque giữ 5 xe gần nhất). Hai hàng rỗng trả None. `so_xe_cho()` trả (số xe ưu tiên, số xe thường). Ví dụ: ưu tiên U1–U5, thường T1, T2 → U1, U2, U3, T1, U4, U5, T2.
* **FR-07:** `TramSac.roi_hang(bien_so_text)`: chuẩn hoá biển số, bỏ xe ở hàng ưu tiên, không có thì ở hàng thường; trả True/False.
* **FR-08:** `tien_sac(kwh, bang_gia=BANG_GIA)` tính bằng đệ quy (không vòng lặp, comprehension, sum, map, reduce), đúng với mọi bảng giá dạng `[(số kWh của bậc, đơn giá), ..., (None, đơn giá)]`. Bảng mặc định: 10 kWh đầu 3.500đ, 20 kWh tiếp 4.000đ, còn lại 4.500đ; `tien_sac(35)` = 137.500.
* **FR-09:** `do_goi_het(cac_n)`: với mỗi n, dựng sẵn list, LinkedQueue, deque n phần tử rồi đo bằng `timeit` (number=1) thời gian lấy hết bằng `pop(0)`, `dequeue()`, `popleft()`; trả list `(n, ms_list, ms_linked, ms_deque)`, làm tròn 1 chữ số thập phân.
* **FR-10:** `main.py`: menu 11 chức năng theo mục 3.2; không dừng vì lỗi nhập liệu; chỉ thoát khi chọn 0.
* **FR-11:** Đánh giá ba hàm `ai_*` trong `ai_thong_ke.py` (giữ, sửa hay loại bỏ, kèm dữ liệu thử). Viết `bo_phien_xong(ds_phien)`: trả list mới các phiên có `trang_thai` khác `"xong"`, giữ thứ tự, không sửa đầu vào, chạy O(n).

### 3.2 Giao diện người dùng

Mỗi lượt in `Chọn chức năng (0-10):`, thực hiện, rồi in một dòng trống. Danh sách nối bằng `", "`, rỗng in `"trống"`. Lỗi `ValueError` in thành `Lỗi: <thông báo>`.

| Chức năng | Nhập | Kết quả hiển thị |
| :--- | :--- | :--- |
| 1\. Xe đến trạm | Biển số: Phần trăm pin: | Đã xếp `<biển số>` vào hàng ưu tiên. / hàng thường. |
| 2\. Gọi xe vào trụ sạc |  | Mời xe `<biển số>` vào trụ sạc. / Không có xe đang chờ. |
| 3\. Xe rời hàng chờ | Biển số: | Xe `<biển số>` đã rời hàng chờ. / Lỗi: Không tìm thấy xe trong hàng chờ |
| 4\. Xem hàng chờ |  | Ưu tiên (`<n>`): `<ds>` Thường (`<n>`): `<ds>` Vừa gọi: `<ds, cũ trước>` |
| 5\. Đặt lịch sạc | Biển số: | Đã đặt lịch cho `<biển số>`. |
| 6\. Huỷ lịch sạc | Biển số: | Đã huỷ lịch của `<biển số>`. / Lỗi: Không có lịch của xe này |
| 7\. Hoàn tác lịch |  | Đã hoàn tác thao tác của `<biển số>`. / Không có thao tác để hoàn tác. |
| 8\. Làm lại lịch |  | Đã làm lại thao tác của `<biển số>`. / Không có thao tác để làm lại. |
| 9\. Tính tiền sạc | Số kWh: | Tiền sạc `<k>` kWh: `<số tiền>`đ (dùng `dinh_dang_tien`) / Lỗi: Số kWh phải là số nguyên từ 1 đến 200 |
| 10\. Đo hiệu năng |  | Bảng 4 cột: n, list.pop(0) (ms), LinkedQueue (ms), deque (ms); dòng tiêu đề và mỗi dòng số liệu nối các cột bằng dấu cách, gạch đứng, dấu cách. Một dòng số liệu cho mỗi n = 20000, 40000, 80000. |
| 0\. Thoát |  | Tạm biệt! |
| Lựa chọn khác |  | Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10. |

* Chức năng 5–8 in thêm `Lịch sạc: <ds>` sau thông báo, trừ khi báo `"Lỗi: Biển số không hợp lệ"` hoặc `"Lỗi: Xe đã có lịch sạc"`.
* Màn hình đầu tiên in tiêu đề `===== VOLTGO - QUẢN LÝ TRẠM SẠC =====` và danh sách chức năng dạng `1. Xe đến trạm` … `0. Thoát` (có sẵn trong `main.py`).

### 3.3 Yêu cầu phi chức năng

| Mã | Yêu cầu |
| :--- | :--- |
| NFR-01 | Hiệu năng: thao tác enqueue, dequeue, push, pop, peek, size, clear, goi_xe O(1); xe_den, roi_hang, huy_lich O(n). |
| NFR-02 | Độ tin cậy: chương trình không dừng vì lỗi với mọi dữ liệu nhập (chữ, số âm, để trống, biển số sai). |
| NFR-03 | Bảo trì: tên `snake_case`, có chú thích ở đoạn xử lý chính; main.py chỉ gọi hàm của các module, không lặp logic nghiệp vụ. |
| NFR-04 | Kiểm thử: `python -m pytest -q` trong voltgo_station chạy bộ test công khai và FR-04, tất cả xanh. |

---

## 4. Bàn giao và nghiệm thu

### 4.1 Sản phẩm bàn giao

* Repository GitHub `[Tên Lớp]_IT301_MiniProject01` chứa toàn bộ thư mục `voltgo_mini_project` (không có `__pycache__`, `.pytest_cache`); nộp link lên Portal trước hạn.
* `PHAN_TICH.md`: lựa chọn cấu trúc dữ liệu cho từng chức năng (cấu trúc, Big-O, lý do, phương án đã loại); Big-O các phương thức chính; số đo FR-09 trên máy mình và nhận xét khi n gấp đôi; phân tích ba hàm `ai_*`.
* `NHAT_KY_AI.md`: link các cuộc trò chuyện với AI, bảng giữ – sửa – loại bỏ cho ba hàm `ai_*`, ít nhất một chỗ AI viết sai hoặc các trường hợp biên đã dùng để kiểm chứng.

### 4.2 Quy định dùng AI

Nhóm A (FR-01 – FR-04) không dùng AI. Nhóm B được dùng AI, phải ghi nhật ký và tự chạy thử. Sinh viên không giải thích được mã nhóm A của mình ở buổi chữa bài thì không được tính điểm phần đó.

### 4.3 Nghiệm thu

Bộ test công khai (`test_cong_khai.py`) kiểm tra trường hợp cơ bản; bộ kiểm tra ẩn của giảng viên chạy thêm trường hợp biên, một kịch bản menu dài có dữ liệu sai, và chạy FR-04 trên các bản mã cố ý cài sai (mỗi bản sai bị test phát hiện mới được điểm).

| Hạng mục | Điểm | Cách chấm |
| :--- | :--- | :--- |
| Nhóm A: FR-01 (12), FR-02 (6), FR-03 (14), FR-04 (8) | 40 | Tự động |
| Nhóm B: FR-05 (5), FR-06 (7), FR-07 (1), FR-08 (6), FR-09 (2), FR-10 (9), FR-11 (8) | 38 | Tự động; nhật ký FR-11 chấm tay |
| PHAN_TICH.md | 17 | Chấm tay |
| Bàn giao đúng quy định | 5 | Chấm tay |
| **Tổng** | **100** |  |