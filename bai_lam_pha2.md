# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 02
- **Họ tên:** Hứa Xuân Thiên
- **Lớp:** HCM_K25_CNTT7
- **Link repository:** https://github.com/C-u-truc-d-li-u-gi-i-thu-t/HCM_KS25_CNTT7_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://chatgpt.com/share/6b20aa98-380c-83ec-a66f-12fe967faf4e

## 4.6. Bệnh nhân rời hàng chờ

> Chấm trực tiếp trên file smilecare/hang_doi.py (phương thức roi_hang).

- [ x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file smilecare/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                                                                                                                        [100%]
2 passed in 0.01s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
PS C:\Users\ASUS\Downloads\starter-kit\starter-kit\smilecare> python kiem_chung.py
TH1. Hàng rỗng, gọi roi_hang("HS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có HS-111, bệnh nhân đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng HS-111, HS-222, HS-333; bệnh nhân cuối rời hàng, sau đó thêm HS-444
   roi_hang trả True; to_list() = ['HS-111', 'HS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm HS-444: to_list() = ['HS-111', 'HS-222', 'HS-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng HS-111, HS-222; gọi roi_hang("HS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['HS-111', 'HS-222']; size() = 2; head is None: False; tail is None: False
PS C:\Users\ASUS\Downloads\starter-kit\starter-kit\smilecare> 

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng | |
| TH2. Hàng chỉ có 1 bệnh nhân, bệnh nhân đó rời hàng |Đúng | |
| TH3. Bệnh nhân cuối rời hàng, sau đó thêm 1 bệnh nhân mới | Đúng| |
| TH4. Mã hồ sơ không có trong hàng |Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n)|Duyệt lần lượt các giá trị trong hàng đợi để tìm giá trị cần xóa, trường hợp xấu nhất phải duyệt hết n node |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)|Chỉ cần cập nhật liên kết next, head, tail và _size mà không cần duyệt thêm danh sách|

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm. Vì dù sử dụng danh sách liên kết đôi, chương trình vẫn phải duyệt qua các node để tìm bệnh nhân có value cần xóa, nên bước tìm kiếm vẫn có độ phức tạp O(n).

Danh sách liên kết đôi chỉ giúp thao tác xóa thuận tiện hơn nhờ có thêm con trỏ prev (trỏ về node trước), chứ không làm giảm thời gian tìm kiếm.

Kết luận: Độ phức tạp tổng thể của roi_hang() vẫn là O(n).
