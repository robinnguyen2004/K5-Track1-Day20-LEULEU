# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Activation Rate (7 ngày)** | Tỷ lệ người học thật (đã lọc `dev`, `labcoach-k3`, UAT) đạt lần đầu **xem hết thực sự ≥ 1 video** (`>= 80%` độ dài, không tính trùng/tua nhảy) **hoặc** **viết & nhờ nhận xét ≥ 1 ý Sổ hiểu bài** trong vòng **7 ngày** kể từ phiên đầu tiên. | `01_learners.csv` (`ma_hv`, `nhom_lop`); `02_app_sessions.csv` (`thoi_diem_vn`, `su_kien`); `04_video_events.csv` (`cac_doan_da_xem`, `su_kien`, `video_seeked`) + `03_videos.csv` (`do_dai_giay`); `07_notebook_entries.csv` (`tao_luc_vn`, `so_lan_nho_nhan_xet`) | **Outcome** *(lần đầu chạm giá trị cốt lõi)* | Gắn với Core Action của cả Preclass; tránh bẫy lấy `ngay_tao_tai_khoan` (tạo hàng loạt) hay `logged_in`/`video_opened` làm activation. |
| 2 | **Video Real Completion Rate** *(Tính năng Xem video · Độ sâu)* | Tỷ lệ cặp `ma_hv × video` đạt tổng thời lượng phát thực tế (gộp khoảng trùng trong `cac_doan_da_xem`) `>= 80%` `do_dai_giay`, loại bỏ lượt tua nhảy thẳng tới `video_ended`. *(Mở rộng: phân tích riêng 6 video thiếu `do_dai_giay`).* | `04_video_events.csv` (`ma_hv`, `video`, `su_kien`, `cac_doan_da_xem`, `tua_tu_giay`, `tua_den_giay`) + `03_videos.csv` (`video`, `do_dai_giay`) | **Outcome** *(tiệm cận tiếp thu trọn bài)* | Tránh bẫy `video_ended` giả (tua tới cuối) và >100% do xem lại đoạn trùng; đo trực tiếp Core Action của tính năng Xem video. |
| 3 | **Self-Typed AI Tutor Rate** *(Tính năng Trợ giảng AI · Chỉ báo sớm)* | Tỷ lệ người học hoạt động (trong khoảng từ `06/10`–`30/11` hoặc toàn kỳ theo N2) có gửi ít nhất 1 tin **tự viết** cho Snoop hoặc trả lời/gọi bạn học AI (loại 2 mẫu câu app tự điền khi bấm nút; Chặng 3 phân tầng thêm tin đào sâu `hoi_sau`, `neu_y_rieng`). | `05_tutor_chat.csv` (`ma_hv`, `ma_tin`, `thoi_diem_vn`, `kenh`, `kieu`, `cau_hoc_vien_viet`) + mẫu số active từ `02`/`04`/`05` | **Output** *(bước trung gian; chuyển sang Outcome khi gắn nhãn độ sâu ở Chặng 3)* | Trả lời câu hỏi sếp về mức độ dùng thật tính năng AI, tránh cộng nhầm `bam_nut` ("giải thích giúp mình...", "Vì sao mình chọn sai...") và tin `coc_loc`. |
| 4 | **Notebook Active Synthesis Rate** *(Tính năng Sổ hiểu bài · Độ rộng & sâu)* | Tỷ lệ người học hoạt động **kể từ ngày ra mắt `17/11/2026`** có ít nhất 1 bản viết ý chính kèm nhờ Snoop nhận xét (`so_lan_nho_nhan_xet >= 1`), theo dõi thêm tỷ lệ có vòng sửa lại (`>= 2` hoặc bấm nghe lại). | `07_notebook_entries.csv` (`ma_hv`, `so_lan_nho_nhan_xet`, `tao_luc_vn`) + `08_notebook_events.csv` (`ma_hv`, `su_kien = so_hieu_bai_reviewed`, `so_hieu_bai_nghe_lai`) + mẫu số active từ `17/11` | **Outcome** *(tự diễn đạt & kiểm chứng hiểu bài)* | Tách người chỉ tò mò mở tab (`so_hieu_bai_opened`) với người thật sự tự viết để kiểm chứng hiểu bài; dùng mẫu số từ `17/11` để công bằng với tính năng mới. |
| 5 | **Weekly Value-Engaged Learners** *(North Star)* | Số người học thật mỗi tuần (và % trên người hoạt động tuần) hoàn thành thực chất ≥ 1 video (`>= 80%` độ dài thực) **hoặc** hoàn thành ≥ 1 vòng viết–nhận xét Sổ hiểu bài (hoặc có tin AI tự viết đào sâu sau khi có nhãn Chặng 3). | `04_video_events.csv` + `03_videos.csv`, `07_notebook_entries.csv`, `08_notebook_events.csv` (gom theo tuần lịch từ `thoi_diem_vn`) | **Outcome** | Đi sát Core Job "hiểu bài trước buổi lớp" theo nhịp tuần; không thể làm đẹp giả bằng spam tin nhắn hay mở video treo tab. |
| 6 | **Weekly Retention Rate (`W1`)** | Tỷ lệ người học trong cohort `W0` (tuần đầu đạt Activation) quay lại thực hiện ít nhất 1 hành vi học tập thực chất trong tuần kế tiếp `W1` (ngày 8–14 sau tuần `W0`). | `02_app_sessions.csv`, `04_video_events.csv`, `05_tutor_chat.csv`, `07_notebook_entries.csv`, `08_notebook_events.csv` (`ma_hv`, `thoi_diem_vn`) | **Outcome** | Đo mức giữ chân bền vững đúng theo nhịp tự nhiên hàng tuần của khoá học thay vì DAU hằng ngày. |
| 7 | **AI Friction & Passive-Watch Guardrail** *(Chỉ số canh chừng)* | Gồm 2 tín hiệu báo động: (a) Tỷ lệ tin hỏi lúc làm bài bị kẹt lặp lại `>= 2` lần cùng câu (`lan_hoi_thu_ve_cung_cau >= 2`) & độ trễ `do_tre_ms` p90; (b) Tỷ lệ lượt flush video do chuyển tab `hidden` hoặc `tua_qua_cau_hoi = 1`. | `05_tutor_chat.csv` (`lan_hoi_thu_ve_cung_cau`, `do_tre_ms`); `04_video_events.csv` (`ly_do_ghi`, `tua_qua_cau_hoi`) | **Output** *(chỉ số canh chừng đo ma sát kỹ thuật/thao tác bề mặt, không phải kết quả hiểu bài)* | Ngăn đội sản phẩm "gian" bằng cách ép mở video (tăng `hidden`/tua) hoặc để AI trả lời vòng vo khiến số tin nhắn tăng nhưng người học vẫn kẹt. |

**Activation:** `lần đầu xuất hiện phiên học/mở video (session_started ở 02 hoặc video_opened ở 04 nếu thiếu 02)` · `lần đầu hoàn thành thực sự ≥ 1 video (>= 80% độ dài thực, không tính trùng/tua cuối) hoặc viết & nhờ Snoop nhận xét ≥ 1 ý Sổ hiểu bài (07)` · `trong vòng 7 ngày kể từ sự kiện bắt đầu`.

**Retention (6 thành phần):**
1. **Ai:** Người học thật (đã lọc tài khoản `dev`, `labcoach-k3` và các tài khoản test/UAT xác định ở Bước 2) đã đạt **Activation** (từ `06/10` trở đi để đủ dữ liệu video).
2. **Mốc bắt đầu:** Tuần `W0` chứa ngày người học đạt **Activation** lần đầu (chỉ tính những cohort có `W0` kết thúc chậm nhất `23/11/2026` để còn đủ 7 ngày quan sát `W1` trước `30/11/2026`).
3. **Hành vi tính là quay lại:** Có ít nhất 1 ngày hoạt động học tập thực chất trong kỳ (phát các đoạn video mới trong `04`, gửi tin AI tự viết trong `05`, hoặc thao tác viết/ôn trong `07`/`08` — không chỉ tính `logged_in` rồi thoát).
4. **Nhịp:** **Theo tuần (7 ngày)**, phù hợp nhịp học bám lịch buổi học của khoá ở Chặng 1.
5. **Kỳ đo:** **Tuần kế tiếp (`W1`: 7 ngày ngay sau tuần `W0`)**; theo dõi bổ sung `W2` cho các cohort đầu.
6. **Mẫu số:** Tổng số người học thật đạt Activation trong cohort `W0` đủ điều kiện quan sát hết tuần `W1` (tức mẫu số thay đổi đúng theo tập người đủ cửa sổ thời gian).

**North Star:** `Weekly Value-Engaged Learners (Số người học thật hoàn thành thực chất ≥ 1 bài/tuần)` · **Chỉ báo sớm:** `Activation Rate (7 ngày) & Self-Typed AI Tutor Rate` · **Chỉ số canh chừng:** `Tỷ lệ kẹt hỏi lặp lại (>= 2 lần cùng câu) / do_tre_ms p90 & Tỷ lệ video hidden / tua qua câu hỏi`.

## Ba giả thuyết
1. Người học **chủ động đặt câu hỏi tự viết hoặc trả lời bạn học AI** (`05_tutor_chat.csv`) thì **tỷ lệ hoàn thành video thực chất (`>= 80%`) cao hơn** nhóm chỉ xem video thụ động, vì việc gỡ được ngay chỗ vướng tại mốc giây đang học giúp họ không bỏ dở video giữa chừng.
2. Phần lớn tin nhắn trong `05_tutor_chat.csv` là **bấm nút gợi ý (`bam_nut`) hoặc hỏi/đáp ngắn** hơn là câu hỏi đào sâu (`hoi_sau`, `neu_y_rieng`); nhưng chính **nhóm người học có tin đào sâu/nêu ý riêng có tỷ lệ quay lại `W1` cao hơn** nhóm chỉ bấm nút, vì họ thực sự hiểu bài chứ không chỉ lấy lời giải nhanh.
3. Người học **viết ý chính và sửa lại theo nhận xét của Snoop** trong Sổ hiểu bài (`07_notebook_entries.csv`, `so_lan_nho_nhan_xet >= 2`) chủ yếu là nhóm đã có mức gắn kết cao từ trước ở Video và AI, trong khi **phần lớn người học phổ thông dừng ngay ở bước mở tab (`so_hieu_bai_opened`) hoặc bỏ qua hoàn toàn**, vì rào cản tự tóm tắt lại bài bằng lời mình quá cao.

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | | | | | |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | | | | | |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | | | | | |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | | | | | |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
