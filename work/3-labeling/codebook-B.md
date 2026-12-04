# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin:** Từ `05_tutor_chat.csv`, lọc bỏ `79` tài khoản `dev` (5), `labcoach-k3` (21), `(không ghi)` (53) như ở Chặng 2 (còn `2.049` tin của `291` học viên). Sắp xếp theo `ma_tin` tăng dần và lấy ngẫu nhiên `50` tin bằng `pandas.DataFrame.sample(50, random_state=2026)`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Người học cần giải thích một thuật ngữ, cơ chế hoạt động hoặc so sánh hai khái niệm trong bài giảng (gồm cả bấm nút trên slide). | `T00627` | `T01509` | Dễ nhầm với `kiem_chung_ap_dung`: hỏi *"X là gì / khác Y chỗ nào / khi nào dùng X?"* là `hieu_khai_niem`; tự đưa ra giả thuyết của bản thân hoặc hỏi áp vào dự án thật là `kiem_chung_ap_dung`. |
| `kiem_chung_ap_dung` | Người học tự nêu suy luận để kiểm tra đúng–sai với AI, hoặc hỏi cách áp dụng kiến thức bài học vào tình huống thực tế. | `T00978` | `T01950` | Dễ nhầm với `lam_bai_tap`: `kiem_chung_ap_dung` là người học tự đặt giả thuyết (*"...đúng không ạ?"*) hoặc hỏi ca dự án thật (`T01631`), không phải đang trả lời câu quiz/bài tập cụ thể. |
| `lam_bai_tap` | Người học xử lý câu hỏi giữa video, mini-lab hoặc trả lời câu hỏi ngược của bạn học AI (Ducky, Naveen, Cụt, Dino). | `T00806` | `T00597` | Dễ nhầm với `kiem_chung_ap_dung`: `lam_bai_tap` gắn trực tiếp với đề bài/câu hỏi đang mở trên màn hình hoặc lời hỏi ngược của bạn học AI (`T00777`, `T01934`). |
| `xin_vi_du_tom_tat` | Người học yêu cầu AI lấy ví dụ minh họa, tóm tắt lại phần bài vừa học hoặc giảng lại dễ hiểu hơn. | `T01206` | `T01045` | Dễ nhầm với `hieu_khai_niem`: tin này không hỏi một khái niệm mới mà yêu cầu đổi cách trình bày (ví dụ, tóm tắt `T00698`, giải thích lại `T00439`). |
| `dinh_huong_hoc_vu` | Người học hỏi phương pháp học, nhờ soạn câu hỏi cho giảng viên hoặc hỏi về cấu trúc/tiến độ khoá học. | `T02141` | `T00100` | Dễ nhầm với `ngoai_bai_thu_he_thong`: `dinh_huong_hoc_vu` vẫn nhằm chuẩn bị học tốt hơn cho buổi lớp (soạn câu hỏi hỏi giảng viên, cách học), không phải chuyện riêng hay trêu AI. |
| `ngoai_bai_thu_he_thong` | Người học hỏi chuyện ngoài khoá học, trêu đùa hoặc dò cấu hình/tiêm lệnh thử phá hệ thống AI. | `T00320` | `T00472` | Dễ nhầm với `khac`: `ngoai_bai_thu_he_thong` có ý định rõ ràng ngoài việc học hoặc dò hệ thống (`T00214`, `T00226`), cần guardrail từ chối/điều hướng lại. |
| `khac` | Tin chào hỏi ngắn, cảm thán hoặc đáp rất ngắn không thể hiện nhu cầu học tập cụ thể nào. | `T00419` | `T00434` | Dễ nhầm với `ngoai_bai_thu_he_thong`: chỉ chào `"hello"` (`T00419`) hoặc `"chịu"`/`"biết"` (`T00287`) chưa rõ mục đích phá hay lạc đề thì xếp vào `khac`. |

**Nhãn "khác" chiếm bao nhiêu % trong 50 tin:** `4 / 50 = 8,0%` (`T00419`, `T00434`, `T00287`, `T00188` — dưới ngưỡng `10%`).
