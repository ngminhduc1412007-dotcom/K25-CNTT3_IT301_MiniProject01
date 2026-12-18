"""Kiểm thử tự viết cho các tình huống biên và luồng nghiệp vụ VoltGo."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong


def test_stack_lifo_va_clear():
    st = LinkedStack()
    assert st.is_empty()
    assert st.size() == 0

    for giatri in ("A", "B", "C"):
        st.push(giatri)

    assert not st.is_empty()
    assert st.size() == 3
    assert st.peek() == "C"
    assert st.pop() == "C"
    assert st.pop() == "B"
    assert st.size() == 1

    st.clear()
    assert st.is_empty()
    assert st.size() == 0

    for thao_tac in (st.pop, st.peek):
        da_bao_loi = False
        try:
            thao_tac()
        except IndexError as exc:
            da_bao_loi = "ngăn xếp rỗng" in str(exc)
        assert da_bao_loi


def test_lich_sac_dat_va_trung_bien_so():
    lich = LichSac()
    lich.dat_lich("30A-111.11")
    lich.dat_lich("51F-222.22")

    da_bao_loi = False
    try:
        lich.dat_lich("30A-111.11")
    except ValueError as exc:
        da_bao_loi = "Xe đã có lịch sạc" in str(exc)
    assert da_bao_loi
    assert lich.ds_lich == ["30A-111.11", "51F-222.22"]

    # Lần đặt trùng không được ghi vào lịch sử hoàn tác
    assert lich.hoan_tac() == "51F-222.22"
    assert lich.ds_lich == ["30A-111.11"]


def test_lich_sac_huy_giu_dung_vi_tri_khi_hoan_tac():
    lich = LichSac()
    lich.dat_lich("30A-100.01")
    lich.dat_lich("30A-100.02")
    lich.dat_lich("30A-100.03")

    assert not lich.huy_lich("29B-999.99")
    assert lich.huy_lich("30A-100.02")
    assert lich.ds_lich == ["30A-100.01", "30A-100.03"]

    assert lich.hoan_tac() == "30A-100.02"
    assert lich.ds_lich == ["30A-100.01", "30A-100.02", "30A-100.03"]

    assert lich.lam_lai() == "30A-100.02"
    assert lich.ds_lich == ["30A-100.01", "30A-100.03"]


def test_lich_sac_lam_lai_xoa_khi_co_thao_tac_moi():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None

    lich.dat_lich("30A-111.11")
    lich.dat_lich("30A-222.22")
    assert lich.hoan_tac() == "30A-222.22"

    # Thao tác mới phải xoá nhánh làm lại cũ
    lich.dat_lich("30A-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["30A-111.11", "30A-333.33"]


def test_tram_sac_bien_so_va_pin_bien():
    tram = TramSac()
    assert tram.xe_den(" 30a-123.45 ", "0") == ("uu_tien", "30A-123.45")
    assert tram.xe_den("30A-123.46", 19) == ("uu_tien", "30A-123.46")
    assert tram.xe_den("30A-123.47", "20") == ("thuong", "30A-123.47")
    assert tram.xe_den("30A-123.48", 100) == ("thuong", "30A-123.48")

    for pin_sai in ("-1", "101", "abc", "12.5", "", True, 101):
        da_bao_loi = False
        try:
            tram.xe_den("30A-999.99", pin_sai)
        except ValueError as exc:
            da_bao_loi = "Pin phải là số nguyên từ 0 đến 100" in str(exc)
        assert da_bao_loi

    for bien_sai in ("", "30A", "1234567"):
        da_bao_loi = False
        try:
            tram.xe_den(bien_sai, "50")
        except ValueError as exc:
            da_bao_loi = "Biển số không hợp lệ" in str(exc)
        assert da_bao_loi

    da_bao_trung = False
    try:
        tram.xe_den("30a-123.45", "80")
    except ValueError as exc:
        da_bao_trung = "Xe đã có trong hàng chờ" in str(exc)
    assert da_bao_trung


def test_tram_sac_chong_doi_uu_tien_va_gan_day():
    tram = TramSac()
    assert tram.goi_xe() is None

    for i in range(1, 5):
        tram.xe_den(f"30A-000.0{i}", 10)
    tram.xe_den("51F-000.01", 60)
    tram.xe_den("51F-000.02", 70)

    thu_tu = [tram.goi_xe() for _ in range(6)]
    assert thu_tu == [
        "30A-000.01",
        "30A-000.02",
        "30A-000.03",
        "51F-000.01",
        "30A-000.04",
        "51F-000.02",
    ]
    assert list(tram.gan_day) == thu_tu[-5:]
    assert tram.goi_xe() is None


def test_tram_sac_roi_hang():
    tram = TramSac()
    tram.xe_den("30A-111.11", 5)
    tram.xe_den("30A-222.22", 50)
    assert tram.so_xe_cho() == (1, 1)

    assert tram.roi_hang("30a-111.11")
    assert tram.roi_hang("30A-222.22")
    assert not tram.roi_hang("30A-333.33")
    assert tram.so_xe_cho() == (0, 0)


def test_tien_sac_cac_bac():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(11) == 39000
    assert tien_sac(30) == 115000
    assert tien_sac(35) == 137500


def test_bo_phien_xong_khong_sua_dau_vao_va_lien_tiep():
    du_lieu = [
        {"bien_so": "30A-1", "trang_thai": "xong", "kwh": 10},
        {"bien_so": "30A-2", "trang_thai": "xong", "kwh": 15},
        {"bien_so": "30A-3", "trang_thai": "dang_sac", "kwh": 5},
        {"bien_so": "30A-4", "trang_thai": "xong", "kwh": 20},
        {"bien_so": "30A-5", "trang_thai": "cho", "kwh": 0},
    ]
    ban_sao = [item.copy() for item in du_lieu]

    ket_qua = bo_phien_xong(du_lieu)
    assert du_lieu == ban_sao
    assert [x["bien_so"] for x in ket_qua] == ["30A-3", "30A-5"]


def test_linked_queue_roi_hang_dau_giua_cuoi():
    q = LinkedQueue()
    for bs in ("A", "B", "C", "D"):
        q.enqueue(bs)

    assert q.roi_hang("B")
    assert q.roi_hang("A")
    assert q.roi_hang("D")
    assert not q.roi_hang("X")
    assert q.to_list() == ["C"]

    q.enqueue("E")
    assert q.dequeue() == "C"
    assert q.dequeue() == "E"
    assert q.is_empty()
