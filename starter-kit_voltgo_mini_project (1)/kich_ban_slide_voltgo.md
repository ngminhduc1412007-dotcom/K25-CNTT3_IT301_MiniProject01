# Kịch bản Slide Thuyết trình: VoltGo Station (Mini Project 01 – IT301)

> [!NOTE]
> Tài liệu được biên soạn dưới góc nhìn sinh viên nghiên cứu trước buổi học dựa trên đặc tả SRS (`DE_BAI.md`) và mã nguồn khởi đầu (`voltgo_station/`), giúp thống nhất kiến trúc, lựa chọn cấu trúc dữ liệu, nhận diện các bẫy cài đặt và chuẩn bị câu hỏi làm rõ với giảng viên.

## Tổng quan thời lượng (8–10 phút · 11 Slide)

| Slide | Chủ đề | Thời lượng |
| :---: | :--- | :---: |
| **01** | Trang bìa: Giới thiệu dự án VoltGo Station | 20s |
| **02** | Bối cảnh thực tế, bài toán & phạm vi | 45s |
| **03** | Kiến trúc 8 module, quy định AI & 6 ràng buộc cứng | 1 phút |
| **04** | Nhóm A (AI-0): Thiết kế `LinkedQueue` & `LinkedStack` | 1 phút |
| **05** | Nhóm A (AI-0): Cơ chế Hoàn tác / Làm lại (`LichSac`) | 50s |
| **06** | Nhóm A (AI-0): Chiến lược viết test biên & chống mutation | 45s |
| **07** | Nhóm B (AI-1): Điều phối 2 hàng chờ chống "đói" (`TramSac`) | 1 phút |
| **08** | Nhóm B (AI-1): Đệ quy tính tiền & dự đoán Benchmark Big-O | 1 phút |
| **09** | Nhóm B (AI-2): Phản biện mã AI trong `ai_thong_ke.py` | 1 phút |
| **10** | Giao diện CLI (`main.py`), bẫy mất điểm & lộ trình triển khai | 50s |
| **11** | Câu hỏi cần làm rõ với Giảng viên trên lớp | 30s |

---

## Slide 1: Trang bìa

* **Tiêu đề:** VOLTGO STATION – HỆ THỐNG ĐIỀU PHỐI TRẠM SẠC XE ĐIỆN
* **Phụ đề:** Nghiên cứu đề bài & Định hướng thiết kế trước buổi học (Mini Project 01 – IT301)
* **Thông tin hiển thị:** Họ tên sinh viên · Lớp · Học phần Cấu trúc dữ liệu và Giải thuật
* **Gợi ý hình ảnh:** Icon trạm sạc xe điện + sơ đồ tối giản hàng xe xếp hàng.

**Lời thoại gợi ý:**
> "Chào thầy/cô và các bạn. Hôm nay mình trình bày kết quả tự nghiên cứu tài liệu SRS và bộ mã nguồn khởi đầu của Mini Project 01 – **VoltGo Station**, nhằm chốt rõ kiến trúc, lựa chọn cấu trúc dữ liệu, nhận diện sớm các bẫy cài đặt và đặt câu hỏi làm rõ trước khi bắt tay vào code."

---

## Slide 2: Bối cảnh & Bài toán thực tế

* **Vấn đề hiện tại:** Trạm sạc ghi hàng chờ bằng giấy → giờ cao điểm xe pin yếu chờ quá lâu; nhưng nếu ưu tiên tuyệt đối xe pin yếu thì xe thường bị bỏ quên (starvation).
* **Giải pháp:** Chương trình dòng lệnh (CLI) Python chạy trên máy tính trạm sạc, thay thế sổ giấy cho nhân viên thao tác.
* **Phạm vi dự án:**

| Trong phạm vi (Cần làm) | Ngoài phạm vi (Không làm) |
| :--- | :--- |
| Hàng chờ 2 mức ưu tiên (`< 20%` vs `>= 20%`) | Lưu trữ ra file hoặc cơ sở dữ liệu |
| Lịch sạc có Hoàn tác / Làm lại | Giao diện đồ hoạ (GUI) |
| Tính tiền theo bậc bằng đệ quy | Quản lý nhiều trạm sạc |
| Đo hiệu năng hàng đợi (`timeit`) & Menu CLI | Thanh toán thực tế |

* **Gợi ý hình ảnh:** Bảng so sánh 2 cột (Trong phạm vi / Ngoài phạm vi).

**Lời thoại gợi ý:**
> "Bài toán xuất phát từ một nghịch lý thực tế ở trạm sạc: làm sao vừa cứu xe sắp hết pin dưới 20%, vừa không để xe thường chờ vô hạn? VoltGo Station giải quyết điều này bằng ứng dụng dòng lệnh gọn nhẹ, tập trung hoàn toàn vào CTDL & giải thuật trong bộ nhớ, chưa mở rộng sang lưu trữ file hay giao diện đồ hoạ."

---

## Slide 3: Kiến trúc hệ thống, Quy định AI & 6 Ràng buộc cứng

### Phân chia 8 module theo mức độ sử dụng AI

```mermaid
flowchart TD
    M["main.py (AI-1): Giao diện Menu CLI 0-10"] --> TS["tram_sac.py (AI-1): Điều phối 2 hàng chờ"]
    M --> LS["lich_sac.py (AI-0): Lịch sạc + Undo/Redo"]
    M --> T["tien_sac.py (AI-1): Tính tiền đệ quy"]
    M --> DHN["do_hieu_nang.py (AI-1): Benchmark timeit"]
    TS --> CTDL["ctdl.py (AI-0): LinkedQueue, LinkedStack"]
    LS --> CTDL
    AI2["ai_thong_ke.py (AI-2): Phản biện mã AI"]
```

* **Nhóm A – AI-0 (Cấm dùng AI, 40đ):** `ctdl.py`, `lich_sac.py`, `test_cua_toi.py` (phải tự giải thích được mã khi chữa bài).
* **Nhóm B – AI-1 (Được dùng AI + ghi nhật ký, 30đ):** `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`.
* **Nhóm B – AI-2 (Phản biện mã AI viết sẵn, 8đ):** `ai_thong_ke.py`.

### 6 Ràng buộc thiết kế bắt buộc (`C-01` – `C-06`)
1. **C-01:** Python 3.10+, chỉ dùng thư viện chuẩn (`pytest` dùng để kiểm thử).
2. **C-02:** `LinkedQueue`, `LinkedStack` chỉ dùng các `Node` nối nhau, **không** dùng `list` hay `deque` bên trong.
3. **C-03:** **Không** dùng `dict`, `set` làm công cụ tra cứu nhanh.
4. **C-04:** Giữ nguyên tên file, lớp, hàm, tham số, thuộc tính và các hàm "Có sẵn"; chỉ viết mã tại `# HOAN_THIEN`.
5. **C-05:** Hàm nghiệp vụ không gọi `input()`, `print()`; báo lỗi bằng `ValueError` / `IndexError` đúng chuỗi thông báo quy định.
6. **C-06:** Test dùng `assert`; kiểm tra ngoại lệ bằng `try/except` (không dùng `pytest.raises`).

**Lời thoại gợi ý:**
> "Điểm rất hay của đề là phân tách rõ 3 mức dùng AI. Nhóm A chiếm 40% số điểm phải tự code 100% và giải thích được khi chữa bài. Ngoài ra có 6 ràng buộc thiết kế cực kỳ quan trọng—chỉ cần lỡ dùng `set` để check trùng biển số, hay gọi `print` trong hàm nghiệp vụ là vi phạm yêu cầu ngay."

---

## Slide 4: Nhóm A (AI-0) – Thư viện CTDL tự cài (`ctdl.py`)

* **`LinkedQueue` (FR-01 – 12đ):** Con trỏ `head`, `tail`, `_size`.
  * `enqueue(value)`, `dequeue()`, `size()`: **$O(1)$**.
  * `roi_hang(value)`: **$O(n)$** — xoá node đầu tiên có giá trị `value`, trả `True/False`.
* **`LinkedStack` (FR-02 – 6đ):** Con trỏ `head` (đỉnh), `_size`.
  * `push`, `pop`, `peek`, `size`, `clear`: tất cả **$O(1)$**.
* **Các trường hợp biên dễ sai nhất:**
  * `dequeue()` phần tử **cuối cùng** → phải đặt cả `head = None` lẫn `tail = None` (nếu quên `tail`, lần `enqueue` sau sẽ lỗi).
  * `roi_hang(value)` ở 4 vị trí: **duy nhất**, **đầu (`head`)**, **giữa**, **cuối (`tail`)** (phải cập nhật `tail = prev`).
  * Thông báo ngoại lệ chuẩn: `IndexError("hàng đợi rỗng")` và `IndexError("ngăn xếp rỗng")`.

* **Gợi ý hình ảnh:** Sơ đồ chuỗi `Node` minh hoạ thao tác xoá `tail` trong `LinkedQueue.roi_hang` với hai con trỏ `prev` và `current`.

**Lời thoại gợi ý:**
> "Khi đọc `ctdl.py`, mình thấy 2 chỗ dễ dính bug nhất ở Nhóm A: một là quên reset `tail = None` khi `dequeue` phần tử cuối cùng; hai là xử lý cập nhật `head` và `tail` trong `roi_hang` khi phần tử cần xoá nằm ở cuối hoặc là phần tử duy nhất."

---

## Slide 5: Nhóm A (AI-0) – Lịch sạc có Hoàn tác / Làm lại (`lich_sac.py`)

* **Cấu trúc dữ liệu:** `ds_lich` (list biển số) + 2 `LinkedStack` (`_lich_su`, `_lam_lai`).
* **Dữ liệu lưu trong stack:**
  * `dat_lich(bien_so)`: thêm cuối `ds_lich`, ghi `("dat", bien_so)` vào `_lich_su`. Trùng biển số báo `ValueError("Xe đã có lịch sạc")`, không ghi stack.
  * `huy_lich(bien_so)`: xoá khỏi `ds_lich`, ghi `("huy", bien_so, vi_tri)` vào `_lich_su` để khi hoàn tác chèn lại **đúng vị trí cũ** (`insert(vi_tri, bien_so)`).
* **Luồng Undo / Redo:**
  * `hoan_tac()`: pop `_lich_su` → đảo ngược trên `ds_lich` → push sang `_lam_lai` → trả biển số (hoặc `None`).
  * `lam_lai()`: pop `_lam_lai` → thực hiện lại trên `ds_lich` → push về `_lich_su` → trả biển số (hoặc `None`).
  * **Quy tắc vàng:** Mọi thao tác mới thành công phải gọi `_lam_lai.clear()`; thao tác thất bại (đặt trùng / huỷ không thấy) giữ nguyên `_lam_lai`.

* **Gợi ý hình ảnh:** Sơ đồ 2 cột ngăn xếp `_lich_su` ⇄ `_lam_lai` với mũi tên Undo/Redo và dấu xoá `_lam_lai` khi có thao tác mới.

**Lời thoại gợi ý:**
> "Ở `lich_sac.py`, việc dùng 2 ngăn xếp giải quyết Undo/Redo rất tự nhiên. Điểm tinh tế là khi huỷ lịch, phải lưu kèm `vi_tri` ban đầu; nhờ vậy khi hoàn tác thao tác huỷ, xe quay lại đúng thứ tự lượt sạc chứ không bị đẩy xuống cuối danh sách. Ngoài ra, thao tác thất bại như đặt trùng hoặc huỷ xe không tồn tại thì **không được** xoá `_lam_lai`."

---

## Slide 6: Nhóm A (AI-0) – Chiến lược kiểm thử (`test_cua_toi.py`)

* **Đặc thù chấm điểm FR-04 (8đ):** Giảng viên chạy bộ test của sinh viên trên các **bản mã cố ý cài sai** (mutation testing) — test phát hiện được lỗi mới có điểm.
* **Yêu cầu:** Tối thiểu 6 hàm test cho FR-01 – FR-03, chỉ dùng `assert` và `try/except`.
* **6 nhóm ca kiểm thử biên dự kiến:**
  1. `LinkedQueue` rỗng (`dequeue`/`peek` ném đúng `IndexError`), 1 phần tử → lấy hết → thêm lại (`head`/`tail` nhất quán).
  2. `LinkedQueue.roi_hang` đủ 4 vị trí (đầu, giữa, cuối, duy nhất) + không tồn tại + trùng giá trị (chỉ xoá node đầu).
  3. `LinkedStack` rỗng, LIFO, `clear()` xong `push` lại, kiểm tra `size()` sau mọi thao tác.
  4. `LichSac`: hoàn tác/làm lại trên rỗng (trả `None`), đặt trùng (không làm mất `_lam_lai`).
  5. `LichSac`: huỷ phần tử ở đầu/giữa rồi `hoan_tac()` kiểm tra giữ nguyên **đúng vị trí cũ**.
  6. `LichSac`: sau `hoan_tac()`, thực hiện thao tác mới thành công → `lam_lai()` phải trả `None`.

**Lời thoại gợi ý:**
> "Khác với bài tập thông thường chỉ test cho có, đề bài nêu rõ bộ test `test_cua_toi.py` sẽ chấm trên các bản mã cố ý cài sai. Vì vậy mình dự kiến thiết kế test nhắm thẳng vào những lỗi kinh điển như quên cập nhật `tail`, sai `_size`, hoặc quên xoá `_lam_lai` sau thao tác mới."

---

## Slide 7: Nhóm B (AI-1) – Điều phối trạm sạc (`tram_sac.py`)

* **Phân loại xe (`xe_den` – FR-05, $O(n)$):**
  * Chuẩn hoá biển số qua `chuan_hoa_bien_so` (sai → `ValueError("Biển số không hợp lệ")`).
  * Kiểm tra pin nguyên `0–100` (sai → `ValueError("Pin phải là số nguyên từ 0 đến 100")`).
  * Kiểm tra trùng ở cả 2 hàng chờ (duyệt $O(n)$ theo `C-03`; trùng → `ValueError("Xe đã có trong hàng chờ")`).
  * Pin `< 20` vào `hang_uu_tien`; `>= 20` vào `hang_thuong`.
* **Luật gọi xe chống "đói" (`goi_xe` – FR-06, $O(1)$):**

```mermaid
flowchart TD
    A["goi_xe()"] --> B{"Cả 2 hàng rỗng?"}
    B -- Có --> C["Trả None"]
    B -- Không --> D{"_lien_tiep == 3 và hang_thuong có xe?"}
    D -- Có --> E["Gọi hang_thuong, _lien_tiep = 0"]
    D -- Không --> F{"hang_uu_tien có xe?"}
    F -- Có --> G["Gọi hang_uu_tien, _lien_tiep += 1"]
    F -- Không --> H["Gọi hang_thuong, _lien_tiep = 0"]
    E --> I["Thêm vào gan_day (deque maxlen=5)"]
    G --> I
    H --> I
```

* **Ví dụ kiểm chứng:** Ưu tiên `U1–U5`, Thường `T1, T2` → thứ tự gọi: `U1, U2, U3, T1, U4, U5, T2`.

**Lời thoại gợi ý:**
> "Trong `tram_sac.py`, `goi_xe()` chỉ dùng hai `LinkedQueue`, một biến đếm `_lien_tiep` và một `deque(maxlen=5)` nên toàn bộ thao tác đạt đúng $O(1)$. Có một chi tiết cần lưu ý: khi đã gọi 3 xe ưu tiên nhưng hàng thường đang **rỗng**, ta vẫn tiếp tục gọi xe ưu tiên bình thường chứ không trả `None`."

---

## Slide 8: Nhóm B (AI-1) – Đệ quy tính tiền & Benchmark hiệu năng

* **Tính tiền bậc thang (`tien_sac.py` – FR-08, 6đ):**
  * Cấm `for`, `while`, comprehension, `sum()`, `map()`, `reduce()`.
  * Ý tưởng đệ quy theo từng bậc `(gioi_han, don_gia)` ở đầu `bang_gia`:
    * **Điều kiện dừng:** `kwh <= 0` → trả `0`; hoặc `gioi_han is None` → trả `kwh * don_gia`.
    * **Bước đệ quy:** `dung = min(kwh, gioi_han)` → trả `dung * don_gia + tien_sac(kwh - dung, bang_gia[1:])`.
  * Kiểm chứng mặc định: `tien_sac(35)` = $10 \times 3500 + 20 \times 4000 + 5 \times 4500 = 137.500$.
* **Đo hiệu năng (`do_hieu_nang.py` – FR-09, 2đ):**
  * Đo thời gian lấy hết `n` phần tử (`n = 20000, 40000, 80000`) bằng `timeit(number=1)`, không tính thời gian dựng dữ liệu.
  * **Dự đoán lý thuyết (cho `PHAN_TICH.md`):**
    * `list.pop(0)`: mỗi lần dịch mảng $O(n)$ → tổng **$O(n^2)$** (`n` gấp đôi → thời gian tăng **~4 lần**).
    * `LinkedQueue.dequeue()` & `deque.popleft()`: mỗi lần $O(1)$ → tổng **$O(n)$** (`n` gấp đôi → thời gian tăng **~2 lần**; `deque` nhanh hơn do cài bằng C).

**Lời thoại gợi ý:**
> "Hai module nhỏ nhưng chứa kiến thức trọng tâm của môn DSA. Với `tien_sac.py`, ta tách bài toán bằng cách tính phần kWh của bậc đầu tiên rồi đệ quy cho phần `kwh` dư và `bang_gia[1:]`. Còn với `do_hieu_nang.py`, thực nghiệm trên `20k–80k` phần tử sẽ chứng minh trực quan vì sao không được dùng `list.pop(0)` làm hàng đợi cho trạm sạc."

---

## Slide 9: Nhóm B (AI-2) – Phản biện mã AI viết sẵn (`ai_thong_ke.py`)

| Hàm | Quyết định dự kiến | Phân tích đúng/sai & Big-O | Dữ liệu thử làm lộ lỗi |
| :--- | :---: | :--- | :--- |
| `ai_tong_kwh` | **Giữ** | Đúng yêu cầu, duyệt 1 lượt **$O(n)$**. | `[{"kwh": 10}, {"kwh": 25}]` → `35` |
| `ai_bo_phien_xong` | **Sửa** | **Sai logic + vi phạm đề + $O(n^2)$:** Vừa duyệt `for` vừa `remove()` làm nhảy cóc bỏ sót phần tử `"xong"` đứng liền kề, đồng thời làm thay đổi `ds_phien` đầu vào. | 2 phiên `"xong"` liên tiếp → vẫn còn sót 1 phiên `"xong"` |
| `ai_dem_luot` | **Cân nhắc giữ / tối ưu** | Đúng kết quả nhưng kém hiệu năng **$O(n^2)$** do tạo `[cap[0] ...]` và gọi `.count(bs)` trong mỗi vòng lặp. | Danh sách lớn (VD: `10.000` biển số) chạy chậm |

* **Hướng viết bản sửa `bo_phien_xong(ds_phien)`:** Duyệt 1 lượt, tạo list mới chứa các phiên có `phien["trang_thai"] != "xong"` → giữ nguyên thứ tự, không sửa đầu vào, đạt **$O(n)$**.

**Lời thoại gợi ý:**
> "Khi soi kỹ `ai_thong_ke.py`, mình phát hiện lỗi rất kinh điển mà AI hay mắc phải ở `ai_bo_phien_xong`: vừa duyệt vòng `for` vừa `remove()` trên chính list đang duyệt. Nếu có hai phiên trạng thái `'xong'` đứng cạnh nhau, khi xoá phiên đầu, phiên thứ hai tụt chỉ số về trước và bị bỏ qua hoàn toàn; chưa kể nó còn làm biến đổi dữ liệu đầu vào. Vì vậy bắt buộc phải viết lại `bo_phien_xong` tạo list mới chạy trong $O(n)$."

---

## Slide 10: Giao diện CLI (`main.py`), Bẫy dễ mất điểm & Kế hoạch triển khai

* **Các "bẫy" dễ mất điểm ở `main.py` (FR-10 – 9đ) & chấm tự động:**
  * In `MENU` đúng **1 lần** ở đầu; mỗi lượt nhắc `Chọn chức năng (0-10): ` và in **1 dòng trống** sau kết quả.
  * Chức năng 5–8 in thêm `Lịch sạc: <ds>` **trừ khi** gặp lỗi `"Biển số không hợp lệ"` hoặc `"Xe đã có lịch sạc"`.
  * Chức năng 9 phải kiểm tra số kWh là **số nguyên từ 1 đến 200** trước khi gọi `tien_sac`.
  * Chức năng 10 nối các cột bảng bằng `" | "` cho 3 mốc `n = 20000, 40000, 80000`.
  * Không dừng chương trình với mọi dữ liệu nhập lỗi (chữ, số âm, bỏ trống, ký tự lạ).
* **Kế hoạch triển khai 4 chặng (theo thang điểm 100đ):**
  1. **Chặng 1 (Nhóm A – 40đ):** Tự code `ctdl.py`, `lich_sac.py` + viết `test_cua_toi.py` (không dùng AI).
  2. **Chặng 2 (Nhóm B – 38đ):** Hoàn thiện `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `bo_phien_xong`, `main.py` + ghi nhật ký vào `NHAT_KY_AI.md`.
  3. **Chặng 3 (Báo cáo – 17đ):** Chạy benchmark trên máy cá nhân và điền `PHAN_TICH.md`.
  4. **Chặng 4 (Nghiệm thu & Bàn giao – 5đ):** Chạy `python -m pytest -q`, thử kịch bản menu dài, dọn sạch `__pycache__` / `.pytest_cache`, đẩy lên GitHub `[Tên Lớp]_IT301_MiniProject01`.

**Lời thoại gợi ý:**
> "Vì bài chấm tự động có kịch bản menu dài với nhiều dữ liệu sai, nên ở `main.py` phải khớp từng dấu chấm, khoảng trắng và ngoại lệ theo mục 3.2. Mình chia lộ trình làm 4 chặng rõ ràng, ưu tiên chốt chắc 40 điểm Nhóm A trước rồi mới sang Nhóm B và viết báo cáo."

---

## Slide 11: Câu hỏi thảo luận & Làm rõ với Giảng viên

1. **Về `xe_den(bien_so_text, pin_text)`:** Nếu truyền `pin_text` là chuỗi có khoảng trắng (`" 15 "`), chuỗi số thực (`"15.0"`), hay `bool` (`True`/`False`) thì cần kiểm tra chặt đến mức nào?
2. **Về `ai_dem_luot` (FR-11) & ràng buộc `C-03`:** Vì `C-03` không cho dùng `dict`/`set` để tra cứu nhanh, với `ai_dem_luot` nên đánh giá **"Giữ"** (chấp nhận $O(n^2)$) hay đề xuất sửa bằng sắp xếp $O(n \log n)$?
3. **Về chức năng 5 & 6 trong `main.py`:** `LichSac.dat_lich` và `huy_lich` nhận biển số đã chuẩn hoá từ `main.py`, hay bản thân `LichSac` có cần tự gọi `chuan_hoa_bien_so` không?
4. **Về `NHAT_KY_AI.md`:** Nếu sử dụng trợ lý AI tích hợp trong IDE (không có URL chia sẻ công khai) thì ghi nhận link/minh chứng theo hình thức nào là hợp lệ?

**Lời thoại gợi ý:**
> "Trên đây là toàn bộ phần phân tích và định hướng thực hiện của mình cho VoltGo Station. Trước khi bắt tay vào lập trình, mình có 4 câu hỏi nhỏ liên quan đến các trường hợp biên và tiêu chí chấm như trên slide, rất mong thầy/cô giải đáp để mình triển khai chính xác nhất. Cảm ơn thầy/cô và các bạn đã lắng nghe!"
