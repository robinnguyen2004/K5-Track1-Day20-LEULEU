# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| 0. Đăng nhập, vào **Lớp học AI** | `02_app_sessions.csv`: `logged_in`, `session_started`, `view_opened` | `thoi_diem_vn`, `thiet_bi` (chỉ có ở `session_started`), `man_hinh` = `classroom` | **Nói được:** vào app lúc nào, bằng thiết bị gì, mở màn nào. **Không nói được:** ở lại bao lâu, vì cả file chỉ có 75 dòng `logged_out` so với 1.850 dòng `logged_in`, nên không tính được độ dài phiên. File chỉ ghi từ 25/09. |
| 1a. Chọn module, mở video | `04_video_events.csv`: `video_opened` | `video`, `ngay_hoc`, `mo_tu_giay` | **Nói được:** mở video nào, xem tiếp hay từ đầu (392/10.082 lần mở có `mo_tu_giay` > 0). **Không nói được:** có xem thật không. Mở không có nghĩa là xem, và một người có thể mở cùng video nhiều lần trong vài giây (ví dụ HV7449CD mở `d04-v01` hai lần cách nhau 15 giây). |
| 1b. Xem ≥ 3 phút, dừng, chuyển tab | `04`: `video_segments_flushed` (+ `video_ended` nếu tới cuối) | `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat`; nối `03_videos.csv` lấy `do_dai_giay` | **Nói được:** những đoạn giây nào **đã phát**. **Không nói được:** người học có đang nhìn màn hình không. Đoạn vẫn phát khi người học đi chỗ khác thì vẫn bị tính là đã xem. 17.043/29.373 dòng flush (58%) để trống `cac_doan_da_xem`, và 2.744 dòng `hidden` có đoạn đã phát ngay trước lúc chuyển tab. Xem lại một đoạn thì đoạn đó xuất hiện nhiều lần, nên phải gộp phần trùng. `video_ended` chỉ cho biết video chạy tới giây cuối, không cho biết đã xem hết (có thể tua tới cuối). |
| 1c. Tua | `04`: `video_seeked` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | **Nói được:** tua từ đâu tới đâu, có tua qua câu hỏi không (27/5.954 lần). **Không nói được:** vì sao tua (đã biết rồi hay chán). |
| 2. Trả lời câu hỏi bật lên giữa video | **Không có sự kiện riêng.** Chỉ có dấu vết gián tiếp: `tua_qua_cau_hoi` = 1 (bỏ qua câu hỏi), hoặc dòng trong `05_tutor_chat.csv` có câu tự điền "Vì sao mình chọn sai câu này?" (105 tin) khi trả lời sai rồi bấm nút | `05`: `cau_hoc_vien_viet`, `dang_lam_bai` | **Không nói được:** người học đã trả lời chưa, chọn đáp án gì, đúng hay sai. **Trả lời đúng không để lại dấu vết nào.** Data chỉ thấy lần sai và chỉ khi người học bấm nút, nên nếu dùng nó để đo mức hiểu bài thì kết quả sẽ lệch về phía sai. |
| 3. Hỏi Snoop một câu | `05_tutor_chat.csv`: `kenh` = `video_question`, `kieu` = `question` | `ma_tin`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `agent_tra_loi`, `vi_tri_trong_video_giay`, `do_tre_ms` | **Nói được:** người học hỏi gì, ở giây nào của bài nào, AI trả lời gì, trả lời mất bao lâu. **Không nói được:** câu trả lời có giúp người học hiểu không. Không có nút đánh giá câu trả lời, không có sự kiện "đã đọc". Câu trả lời cũng có khi lạc đối tượng: T00002 ghi `agent_tra_loi` = Snoop nhưng câu trả lời lại mở đầu bằng "Ducky ơi…", tức là nói với bạn học AI chứ không phải với người học, và cột `video` là tên file lời giảng, không nối thẳng với file 04 được. Muốn nối thì nối theo `ngay_hoc`. |
| 4a. Bạn học AI lên tiếng | `06_ai_classmate_messages.csv`: mỗi dòng là một lần lời nói hiện ra | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` | **Nói được:** lời nào hiện ra với ai, ở giây nào. **Không nói được:** người học có đọc không. Một lời hiện lại mỗi lần xem lại đoạn đó, nên đếm số lần hiện sẽ ra số lớn hơn thực tế. Thêm nữa, 7.095/16.577 dòng là của **Trợ giảng Snoop** chứ không phải bạn học AI, và 7.122 dòng không có `loi_ai_ma`. Phải lọc riêng trước khi gọi đây là "bạn học AI tự lên tiếng". |
| 4b. Trả lời bạn ấy / gọi `@tên` | `05`: `kenh` = `video_discussion_reply`, `kieu` = `reply` hoặc `mention` | `dang_tra_loi_loi_ai_ma` (nối `loi_ai_ma` ở file 06), `loi_ai_dang_duoc_tra_loi`, `agent_duoc_goi`, `agent_tra_loi` | **Nói được:** người học có tương tác hai chiều với bạn học AI (223 tin trả lời, 88 tin gọi `@tên`). **Không nói được:** 62/223 tin trả lời không có mã lời AI (trước 23/09 chưa ghi), nên không nối ngược về file 06 được. Trả lời một chữ ("ok") trông y hệt một câu trả lời có suy nghĩ. |
| 5. Bôi đen câu trên slide, bấm hỏi | `05`: tin có câu tự điền "giải thích giúp mình đoạn này trong bài giảng: …" | `cau_hoc_vien_viet`, `kieu` = `question` | **Nói sai:** câu này ghi chung cột `cau_hoc_vien_viet` như thể người học tự gõ, nhưng thật ra là app tự điền (434 tin, khoảng 20% số tin chat). Nếu không tách ra thì đếm "số câu hỏi người học tự viết" sẽ ra cao hơn thực tế. |
| 6a. Mở tab Sổ hiểu bài | `08_notebook_events.csv`: `so_hieu_bai_opened` | `module`, `so_y_cua_phan`, `so_y_da_viet` | **Nói được:** mở sổ ở phần nào, đã viết bao nhiêu ý. Chỉ có từ 17/11. **Không nói được:** ở trong sổ bao lâu. Chỉ có 19 dòng `so_hieu_bai_closed` so với 499 dòng `opened`, nên cột `so_giay` gần như không dùng được. |
| 6b. Viết lại ý chính, nhờ Snoop nhận xét | `07_notebook_entries.csv` (bản cuối) + `08`: `so_hieu_bai_reviewed` (mỗi lần nhờ nhận xét) | `07`: `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `che_do`; `08`: `lan_nho_nhan_xet` | **Nói được:** người học tự viết lại ý bằng lời mình, sửa rồi nhờ nhận xét lại bao nhiêu lần (62/104 bản chỉ nhờ 1 lần, có một bản nhờ tới 20 lần). Đây là dấu vết gần với "hiểu bài" nhất. **Không nói được:** file 07 chỉ giữ **bản cuối**, nên không thấy bản nháp hay việc sửa sau nhận xét có tốt lên không. Viết mà không bấm nhờ nhận xét thì không để lại dòng nào ở file 08. |

**Việc không để lại dấu vết:** trả lời đúng câu hỏi bật lên; đọc câu trả lời của Snoop; đọc lời bạn học AI; gõ nháp rồi xoá (data dictionary nói rõ không có chữ gõ nháp).

**Dấu vết có thể nói sai:** (1) `video_segments_flushed` ghi "đã phát", không ghi "đã xem"; (2) câu tự điền khi bôi đen slide nằm chung cột với câu người học tự viết; (3) file 06 trộn lời của Snoop với lời bạn học AI, và một lời bị đếm lại mỗi lần xem lại đoạn đó; (4) `video_ended` có thể do tua tới cuối.


**Câu hỏi Snoop và câu trả lời** (ảnh chụp)

![Câu hỏi gửi Snoop và câu Snoop trả lời](./img/snoop.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao: Câu trả lời có giúp tôi hiểu, tuy nhiên Agent đang trả lời thừa ngữ cảnh.

## Core Action Card (Bước 2)

**Core job của người học:**

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | | | |
| Xem video | | | |
| Trợ giảng AI | | | |
| Sổ hiểu bài | | | |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action … thường xảy ra …, vì …. Vì vậy nhịp đo hợp là …, không phải ….

**Quan sát từ `02_app_sessions.csv`:**
