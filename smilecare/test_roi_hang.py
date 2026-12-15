"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục smilecare: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""

from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("HS-111")
    q.enqueue("HS-222")
    q.enqueue("HS-333")

    # Xóa bệnh nhân cuối hàng
    assert q.roi_hang("HS-333") is True

    assert q.to_list() == ["HS-111", "HS-222"]
    assert q.size() == 2

    # Kiểm tra tail
    assert q.tail.value == "HS-222"
    assert q.tail.next is None

    # Thêm bệnh nhân mới sau khi xóa
    q.enqueue("HS-444")

    assert q.to_list() == ["HS-111", "HS-222", "HS-444"]
    assert q.tail.value == "HS-444"


def test_roi_benh_nhan_dau_hang():
    q = LinkedQueue()

    q.enqueue("HS-111")
    q.enqueue("HS-222")
    q.enqueue("HS-333")

    # Xóa bệnh nhân đầu hàng
    assert q.roi_hang("HS-111") is True

    assert q.to_list() == ["HS-222", "HS-333"]
    assert q.size() == 2

    # Kiểm tra head và tail
    assert q.head.value == "HS-222"
    assert q.tail.value == "HS-333"

    # Xóa mã không tồn tại
    assert q.roi_hang("HS-999") is False

    assert q.to_list() == ["HS-222", "HS-333"]
    assert q.size() == 2
