# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Số liệu tính bằng `tools/chang4_truc.py` (các trục của từng người) và `tools/chang4_phan_nhom.py` (chia nhóm, bảng so, kiểm nhóm pro). Giữ đúng quy ước Chặng 2: bỏ tài khoản `dev`, `labcoach-k3`, `(không ghi)`; cửa sổ `06/10–30/11`; **người hoạt động** là người có dấu vết ở 02/04/05/07/08 trong cửa sổ (**589** người); xem hết là cộng các đoạn đã phát, đoạn trùng chỉ tính một lần, đạt ≥ 80% độ dài video.

## Định nghĩa nhóm

Ba trục để chia:
- **Độ đều đặn:** `so_ngay`, số ngày khác nhau có dấu vết (trung vị 2, p75 là 4).
- **Mức chủ động với AI:** `tin_tu_go` là tin ở 05 **không** phải câu bấm nút, và **không** chép nguyên câu gợi ý trên slide (luật 10 của bộ nhãn A, xem mục kiểm bên dưới). `tra_loi_ban_hoc_ai` là tin tự gõ có `kieu = reply`.
- **Sổ hiểu bài:** `y_da_viet`, số ý đã viết ở 07.

**Video không dùng để chia nhóm.** Nhờ vậy, so video giữa các nhóm không bị vòng lặp.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | `so_ngay ≤ 2` | 303 | 51,4% |
| Học đều | `so_ngay ≥ 3`, không đạt điều kiện Học chủ động | 233 | 39,6% |
| Học chủ động (pro) | `so_ngay ≥ 3` **và** một trong ba: (`tin_tu_go ≥ 5` rải trên ≥ 2 ngày) **hoặc** `tra_loi_ban_hoc_ai ≥ 2` **hoặc** `y_da_viet ≥ 1` | 53 | 9,0% |

**Vì sao chọn ngưỡng này:**
- `so_ngay ≥ 3` cao hơn trung vị (2), nên loại được người chỉ vào một buổi rồi qua đêm.
- `≥ 5 tin tự gõ` gần p90 của trục (5 tin).
- Điều kiện "rải trên ≥ 2 ngày" để không tính người chỉ hỏi dồn trong một buổi. Nhóm Ghé qua có 12 người hỏi dồn ≥ 5 tin trong 1–2 ngày, và họ xem hết trung bình chỉ 0,4 video.

**Độ nhạy:** khi đổi ngưỡng, số người nhóm pro dao động từ 40 (`≥ 4 ngày`) đến 63 (`≥ 1 lần trả lời` hoặc `tin rải trên ≥ 1 ngày`). Cỡ nhóm pro nhỏ (dưới 10% người hoạt động), nên mọi so sánh với nhóm này chỉ đọc như xu hướng.

**Đã kiểm nhóm pro không lẫn tài khoản không phải người học:**

| Kiểm gì | Kết quả |
|---|---|
| Nhóm lớp | 51/53 thuộc `AI20K Level 3-4`, 1 thuộc `3A`, 1 thuộc `3B`. Không có `dev`, `labcoach-k3`, `(không ghi)`. Tài khoản được tạo đúng hai đợt nhập lớp (05/11: 51 người, 10/09: 2 người) |
| **Nhiều chỉ vì bấm nút hoặc chép gợi ý** | Bản đếm đầu (chỉ bỏ câu bấm nút, như Chặng 2) cho **61** người pro. Đọc log thì thấy `HV40DBB4` có 21/23 tin "tự viết" là chép nguyên câu gợi ý trên slide (vd. `T01244`, `T01404`). Lập danh sách 178 câu gợi ý (lấy từ các câu bấm nút ở 05) rồi đối chiếu thì có **138/1.111** tin "tự viết" là chép. Bỏ các tin chép thì **8 người rời nhóm pro**: 58/82 tin "tự viết" của họ là chép. Định nghĩa trên đã dùng `tin_tu_go` sau khi bỏ tin chép |
| Tin kiểu chào, thử, dò hệ thống | 33/626 tin tự viết. Chỉ 1 người (`HVBE2A01`) có hơn nửa số tin là kiểu này, nhưng người này vào nhóm nhờ Sổ hiểu bài nên vẫn giữ |
| Để video chạy ở tab khác | 11 người có ≥ 20 lần ghi đoạn phát mà > 80% là do chuyển tab, 7 người trong số đó không xem hết video nào. Họ vẫn vào nhóm nhờ chat hoặc Sổ, nên không ảnh hưởng tới cột Trợ giảng AI. Riêng cột Video của nhóm pro có lẫn người treo tab. Người dị thường ở Chặng 2 (`HV0C9965`, 1.325 lần chuyển tab) rơi vào nhóm Học đều vì không có tin tự gõ nào |

Đường vào nhóm pro: 34 người nhờ tin tự gõ, 6 người chỉ nhờ trả lời bạn học AI, 13 người chỉ nhờ Sổ hiểu bài.

## So sánh ba tính năng giữa các nhóm

Ô có dấu `*` là hệ quả của chính định nghĩa nhóm (vòng lặp), không phải phát hiện. Cột Sổ hiểu bài chia cho người của nhóm có hoạt động từ 17/11 (ngày ra mắt).

| Nhóm | Video (số video xem hết…) | Trợ giảng AI (tin tự viết, trả lời bạn học AI…) | Sổ hiểu bài |
|---|---|---|---|
| **Ghé qua** (303) | 11,9% có xem hết ≥ 1 video · **10,5%** cặp người × video xem hết (120/1.147) · 74,8% lần ghi đoạn phát là do chuyển tab | 20,1% có nhắn AI · 17,5% có tin tự gõ · TB 0,6 tin tự gõ · trả lời bạn học AI 2 lần trên 1.388 lời hiện ra | mở 36,6% (30/82) · viết ý 7,3% (6/82) |
| **Học đều** (233) | 55,8% có xem hết ≥ 1 video · **51,9%** cặp xem hết (1.504/2.897) · TB 6,5 video xem hết | 39,9% có nhắn AI · 28,8% có tin tự gõ* · **54,4% tin là bấm nút** (334/614), 14,2% là chép gợi ý · trả lời bạn học AI **10 lần trên 10.966 lời hiện ra** | mở 29,2% (54/185) · viết ý 0%* |
| **Học chủ động** (53) | 79,2% có xem hết ≥ 1 video · **53,1%** cặp xem hết (471/887) · TB 8,9 video xem hết | 96,2% có nhắn AI · TB 11,0 tin tự gõ* · 21,0% tin là bấm nút · 52,8% người có trả lời bạn học AI* · **155 lần trả lời trên 3.989 lời hiện ra** | mở 61,7% (29/47) · viết ý 40,4% (19/47)* |

**Đọc bảng:**
- **So sánh không vòng lặp là cột Video, và ở đó hai nhóm quay lại đều gần như ngang nhau:** cặp xem hết 53,1% ở nhóm pro, 51,9% ở nhóm Học đều. Nhóm pro xem nhiều video hơn (8,9 so với 6,5) nhưng không xem kỹ hơn. Ở bản đếm thô (chưa bỏ tin chép gợi ý), chênh lệch là 58,3% so với 49,7%. Phần chênh đó đến từ 8 người chép gợi ý, vốn là người xem video rất chăm (163/201 cặp xem hết).
- **Nhóm Học đều có thấy bạn học AI nhưng gần như không đáp:** 10.966 lời hiện ra, 10 lần trả lời. Họ dùng AI chủ yếu qua nút bấm sẵn (54,4% tin).
- **Độ sâu, đo bằng nhãn A trên mẫu 300 tin của Chặng 3** (nhóm được chia không dùng nhãn, nên phép so này không vòng lặp): 25,8% tin của nhóm pro là đào sâu hoặc nêu ý riêng (31/120), nhóm Học đều 7,7% (8/104). Nhóm Ghé qua 31,6% nhưng chỉ có 38 tin.

## Chân dung 4 pro user (mỗi người đọc 2)

Chọn 4 người đi vào nhóm pro theo bốn đường khác nhau. Nhãn A cho **mọi tin** của 4 người (164 tin) nằm ở [4-pro-users/labels-A-pro.csv](4-pro-users/labels-A-pro.csv), chỉ có mã tin, nhãn và ghi chú, không có chữ của người học. Nhãn do Claude gắn nháp; người đọc soát lại và sửa nếu cần. Trên 33 tin trùng với mẫu Chặng 3, nhãn nháp khớp nhãn Gemini 25/33. Các tin lệch nằm ở ranh giới `hoi_sau` hay `tu_hoi` và ở những tin chép gợi ý mà Gemini không nhận ra.

Mức A: 0 không về bài · 1 bị động · 2 tự hỏi · 3 đào sâu · 4 nêu ý riêng.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HV2CCF09` · vào nhóm nhờ trả lời bạn học AI | 5 ngày, học thành hai buổi dài, mỗi buổi khoảng 1 giờ (11/11 sáng, 15/11 đêm), mỗi buổi xem nhiều video của ngày 3–5 rồi ngày 8. Xem hết 21/24 video, ít chuyển tab (29%), không tua | Gần như toàn bộ là đáp lời Ducky và Naveen ở ngày 5 (đánh giá) và ngày 8 (workflow hay agent): 30/38 tin là trả lời | 38 tin: mức 0: 1 · mức 1: 24 · mức 2: 1 · mức 3: 2 · **mức 4: 10** | **Sâu thật.** 12/38 tin ở mức 3–4. Ý riêng xuất hiện ở lượt 2–3 của chuỗi, sau khi bạn học AI hỏi vặn (`T01003`→`T01004`→`T01005`, `T01439`→`T01441`) | Để hiểu: tự đưa giả thuyết rồi nhờ kiểm (`T00978`), chấp nhận bị chỉnh "gần đúng" rồi nói tiếp | 4/5 tốt: `T00978` ✓ sửa đúng chỗ nhầm về trí nhớ · `T00983` ✓ · `T01011` ✓ · `T01420` ✓ (người học nói "không biết", AI giải thích giúp) · `T00980` ✗ nói người học chọn C trong khi họ vừa trả lời B | Hoàn |
| `HV2F457E` · vào nhóm nhờ tin tự gõ (nhiều nhất nhóm: 48) | 15 ngày, rải rác 10/11–28/11, nhiều buổi tối. **94% lần ghi đoạn phát là do chuyển tab**, xem hết chỉ 4/17 video | Phần lớn hỏi định nghĩa ngày 1 (AI, LLM, MCP), hỏi tóm tắt "nội dung chính hôm nay", và xin AI làm việc ngoài vai: gửi file, gửi email, gọi điện hỗ trợ (`T01321`, `T01334`) | 49 tin: **mức 0: 22** · mức 1: 2 · mức 2: 22 · mức 3: 2 · mức 4: 1 | **Chỉ nhắn nhiều.** Chỉ 3/49 tin ở mức 3–4. 8 tin tự hỏi là hỏi lại gần y câu cũ, cách nhau từ vài phút tới vài ngày (`T01383`, `T01389`) | Dùng như trợ lý đa năng: xin tài liệu, tóm tắt, hỗ trợ. Có một lần phản biện AI khi AI trả lời lệch ý (`T00992`) | 1/5 tốt: `T00987` ✓ giải thích API kiểu đời thường, rõ · `T00918` ✗ hỏi máy tính tay có phải AI, Snoop trả lời theo câu quiz đang mở · `T00991` ✗ hỏi MCP là gì, Snoop mở đầu "Bạn chọn B là đúng rồi" · `T01337` ½ gọi MCP là "ngoài bài giảng" dù MCP có ở ngày 3 · `T01381` ✗ câu trả lời dự phòng không thành câu | Hưng |
| `HVFE6ABE` · dùng cả ba tính năng, 19 ý trong Sổ | 15 ngày, đều nhất trong bốn người (09/11–25/11), sáng sớm và đêm muộn, ôn lại cả ngày 1 khi đã học tới ngày 7. Xem hết 53/57 video | Bấm nút giải thích slide và nút "Vì sao mình chọn sai" rất nhiều (30/51 tin). Tự hỏi về chi phí token, RAG, Agent Card. Sổ: viết 19 ý của ngày 1–2 trong hai buổi (24/11 đêm, 25/11 sáng), 29 lần nhờ nhận xét, 10 lần nghe lại đoạn giảng | 51 tin: mức 1: 31 · mức 2: 10 · mức 3: 5 · **mức 4: 5** | **Sâu thật, nhưng phần sâu nằm ở Sổ và chuỗi trả lời, không nằm ở số tin.** Trong chat: tự đặt phép so sánh (`T01491`, `T01681`). Trong Sổ: Snoop chỉ ra những chỗ hiểu sai mà chat không lộ ra, ví dụ knowledge cutoff và chuyện model có trí nhớ | Để hiểu. Hay hỏi "vì sao chọn sai" sau mỗi câu quiz, rồi hỏi tiếp cách tính (`T01707`) | 1/5 tốt: `T01491` ✓ · `T00833` ✗ **từ chối nhầm**: xin ví dụ về chi phí chìm và hiệu ứng neo vừa được giải thích, Snoop bảo "chưa được nhắc tới trong bài" · `T00834` ✗ từ chối nhầm lần hai · `T00972` ✗ người học nêu ví dụ của chính mình, bạn học AI đáp một câu vô nghĩa · `T01707` ✗ hỏi confusion matrix, Snoop lặp lại đáp án quiz | Hoàn |
| `HV4BC9CA` · vào nhóm chỉ nhờ Sổ (5 ý, 10 lần nhờ nhận xét) | 4 ngày, nhưng gần hết dồn vào buổi sáng 30/11 (ngày cuối data), làm ngày 14. Chat 26 tin trong 45 phút, rồi viết Sổ ngay sau đó | Thuật ngữ triển khai và vận hành ngày 14 (p99, SLI, pass^k, canary), làm mini lab về thời gian chờ và thử lại | 26 tin: mức 1: 7 · mức 2: 11 · **mức 3: 7** · mức 4: 1 | **Sâu một phần.** Có nhiều câu hỏi tiếp về công thức và thuật ngữ vừa xuất hiện trong câu trả lời (`T02189`, `T02204`). 3 tin trùng câu gợi ý, thêm 7 tin văn phong giống câu gợi ý (đánh "nghi chép?") | Cả hai: tự tính có lý do (`T02196`), nhưng khi Snoop ở chế độ lab không đưa đáp án (`T02195`) thì chép lại đúng đề ở ngoài chế độ lab và nhận đủ lời giải (`T02202`) | 4/5 tốt: `T02195` ✓ gợi mở, không đưa đáp án · `T02196` ✓ chỉ ra cấu hình sát mép 30 giây · `T02198` ✓ · `T02204` ✓ công thức pass^k kèm điều kiện độc lập · `T02202` ✗ cùng câu hỏi lab nhưng ngoài chế độ làm bài thì Snoop đưa nguyên lời giải | Hưng |

**Kết luận về độ sâu:** 2/4 người sâu thật (`HV2CCF09`, `HVFE6ABE`), 1 người sâu một phần (`HV4BC9CA`), 1 người chỉ nhắn nhiều (`HV2F457E`). Người nhắn nhiều nhất lại là người nông nhất. Tính chung 164 tin, chỉ 33 tin (20%) ở mức 3–4. Ngoài ra, `HV40DBB4` (đã bị loại ở bước kiểm) có 25 tin, 23 tin là bấm nút hoặc chép gợi ý: theo số đếm thô thì người này là pro, nhưng đọc log thì là người học bị động.

**Về chất lượng câu trả lời (20 câu chấm):** 10 câu tốt, 1 câu nửa được, 9 câu có lỗi. Lỗi lặp lại ở nhiều người:
- **Snoop trả lời về câu quiz đang mở thay vì câu được hỏi.** Gặp ở `T00918`, `T00991` và `T01707`. Đọc lại 32 câu trả lời có nhắc đáp án trong 127 tin tự gõ lúc đang mở câu hỏi hoặc lab: **11 câu lệch, của 7 người**.
- **Từ chối nhầm hoặc gọi là "ngoài bài"** với nội dung có trong khoá, chỉ vì không nằm ở video đang mở (`T00833`, `T01337`). 233/2.213 câu trả lời mở đầu bằng "Phần này ngoài bài giảng".

## So với số đông

- **Điều pro làm mà nhóm khác gần như không làm: đáp lời bạn học AI.** Nhóm Học đều thấy 10.966 lời của Ducky, Naveen, Cụt, Dino nhưng chỉ đáp 10 lần (0,1%). Nhóm pro đáp 155 lần trên 3.989 lời (3,9%), và 52,8% người trong nhóm có đáp ít nhất một lần. Trên mẫu 300 tin của Chặng 3, tin trả lời chỉ chiếm 8% số tin (25/300) nhưng chứa 13/22 tin nêu ý riêng. 56% tin trả lời ở mức 3–4, trong khi ở tin hỏi chỉ 15%.
- **Điều có ở cả hai nhóm, chỉ khác mức độ:** học dồn thành buổi dài. 62% người pro và 58% người Học đều có ít nhất một ngày xem video của ≥ 3 ngày học khác nhau. Bấm nút cũng có ở cả hai nhóm, nhưng chiếm 54% tin của nhóm Học đều và 21% tin của nhóm pro.
- **Điều không khác:** độ kỹ khi xem video (cặp xem hết 53% so với 52%).
- **Có dạy được qua thiết kế không:** có thể. Lời bạn học AI hiện như một dòng chat thụ động, không có nút đáp. Ở người sâu, chính câu hỏi vặn của bạn học AI kéo câu trả lời từ ngắn sang có lý do. Đây là hành vi sản phẩm tạo ra được cho người khác, không phụ thuộc vào tính cách người học.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Ý riêng của pro user xuất hiện khi AI hỏi ngược và hỏi vặn, không phải khi họ tự hỏi.** Trong 164 tin của 4 pro, 13/17 tin nêu ý riêng là tin trả lời bạn học AI, đến từ 3/4 người. Chuỗi điển hình: lượt 1 trả lời ngắn, bạn học AI hỏi "cụ thể là gì", lượt 2–3 mới có lý do. Ví dụ:
   - `HV2CCF09`: `T01003` "vì mỗi việc đều có mức độ quan trọng khác nhau", rồi `T01004` nêu lý do cụ thể, rồi `T01005` thêm hậu quả cụ thể.
   - `HVFE6ABE`: `T00902`, rồi `T00903` "thiếu vật cần mua, nếu không thì tư vấn viên hỗ trợ kiểu gì?"
   - `HV2F457E`: `T00995` trả lời mơ hồ, rồi `T00997` nêu lý do.

   Cả `HV4BC9CA` cũng vậy: tin nêu ý riêng duy nhất (`T02196`) đến ngay sau khi Snoop ở chế độ lab hỏi lại "bạn nghiêng về nút nào, vì sao" (`T02195`). Trên mẫu 300 tin toàn hệ thống, pattern này vẫn đúng (13/22 tin nêu ý riêng là tin trả lời).
2. **Đếm tin tự viết đánh giá quá cao mức chủ động: nhiều tin "tự viết" của pro thực chất là chép, hỏi lặp hoặc nhờ việc ngoài vai.**
   - `HV2F457E` có nhiều tin tự gõ nhất nhóm (48), nhưng 22 tin không về bài: xin file, xin gọi điện hỗ trợ (`T01321`, `T01334`). Thêm 8 lần hỏi lại gần y câu cũ (`T01383`, `T01391`).
   - `HV4BC9CA` chép câu gợi ý (`T02186`, `T02193`) và chép đề lab để lấy lời giải ngoài chế độ làm bài (`T02195`→`T02202`).
   - `HV40DBB4` chép 21 câu gợi ý (`T01244`, `T01404`) và chỉ nhờ vậy mới vào được nhóm pro theo bản đếm thô.

   Trên toàn hệ thống, 138/1.111 tin "tự viết" (12%) là chép nguyên câu gợi ý. Nếu không đọc log, 8/61 "pro user" là người học bị động.

**Đề xuất cho sản phẩm:** biến lời hỏi ngược của bạn học AI thành **điểm dừng có ô trả lời** (nút "Mình nghĩ là…" và ô gõ ngay dưới lời của Ducky hoặc Naveen), và cho bạn học AI **hỏi vặn thêm một lượt** khi câu trả lời ngắn. Thử trước với nhóm Học đều, nhóm hiện thấy 10.966 lời mà chỉ đáp 10 lần. Đo bằng tỷ lệ trả lời trên số lời hiện ra, và tỷ lệ tin trả lời ở mức 3–4. Đi kèm một việc sửa nhanh: khi người học đang mở câu hỏi mà hỏi sang ý khác, Snoop trả lời câu được hỏi trước, sau đó mới nhắc tới câu quiz.

**Sự kiện còn thiếu:** **nguồn của mỗi tin nhắn** (`nguon_tin`: gõ tay, dán, hay bấm thẻ gợi ý hoặc chép đề), kèm **lời bạn học AI có hiện trên màn hình đang mở không** (tab đang hiện, ô trả lời có được mở không). Không có sự kiện thứ nhất, nhóm phải đoán tin chép bằng cách so chữ với danh sách câu gợi ý. Cách này chỉ bắt được câu gợi ý đã có người bấm, nên bỏ sót (`HV4BC9CA` còn 7 tin "nghi chép?"). Không có sự kiện thứ hai thì không biết 10.966 lời "hiện ra" với nhóm Học đều có thật sự được nhìn thấy không, trong khi 59% lần ghi đoạn phát của nhóm này là do chuyển tab.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ** để nói sản phẩm giúp hiểu bài, vì log không đo được hiểu bài. Nhưng AI đáng đầu tư tiếp **có trọng tâm**: phần tạo ra suy nghĩ là AI hỏi ngược người học, không phải AI trả lời.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **35,3%** (208/589) | Người hoạt động có xem hết ≥ 1 video: cộng các đoạn đã phát, đoạn trùng chỉ tính một lần, đạt ≥ 80% độ dài video | 589 người học thật có dấu vết ở 02/04/05/07/08, 06/10–30/11 (đã bỏ `dev`, `labcoach-k3`, `(không ghi)`) |
| **28,2%** (166/589) người có tin tự gõ cho AI, nhưng chỉ **18%** tin là đào sâu hoặc nêu ý riêng (54/300) | Tin tự gõ: không phải câu bấm nút, không chép nguyên câu gợi ý. Đào sâu hoặc nêu ý riêng: nhãn A `hoi_sau` hoặc `neu_y_rieng` | 589 người hoạt động. 300 tin là mẫu ngẫu nhiên (seed 2026) trong 2.049 tin sạch, nhãn do model gắn ở Chặng 3 (độ khớp với nhãn tay đo trên 30 tin là 83%, đo bằng Claude, chưa đo trực tiếp model đã gắn) |
| **1,0%** (167/16.343) lời bạn học AI được trả lời, nhưng **56%** tin trả lời là đào sâu hoặc nêu ý riêng (14/25), so với **15%** ở tin tự hỏi (40/275) | Lời bạn học AI: một dòng ở 06 hiện ra với người học. Trả lời: tin ở 05 có `kieu = reply` | 16.343 lời hiện với 589 người hoạt động. 25 tin trả lời và 275 tin còn lại trong mẫu 300 tin |

**Một đề xuất cho đội sản phẩm:** đầu tư AI vào **hỏi ngược**, không phải vào trả lời nhiều hơn. Làm lời bạn học AI thành điểm dừng có ô trả lời và hỏi vặn thêm một lượt, thử với nhóm Học đều (233 người, 39,6%). Thước đo thành công: tỷ lệ trả lời lời bạn học AI tăng từ 1% lên mức đo được, và tỷ lệ tin ở mức 3–4. Cùng lúc, sửa lỗi Snoop trả lời theo câu quiz thay vì câu được hỏi (11/32 câu lệch khi đang mở bài).

**Một điều tracking còn thiếu:** **kết quả học**. Log không ghi người học trả lời đúng hay sai câu hỏi giữa video (chỉ suy ra được qua nút "Vì sao mình chọn sai"). Log cũng không ghi kết quả hay mức tham gia ở buổi lớp sau đó. Vì vậy mọi con số trên chỉ đo **làm gì**, chưa đo **hiểu tới đâu**. Cần thêm sự kiện `quiz_answered` (câu, lựa chọn, đúng hay sai, lần thử), và nối được với dữ liệu buổi lớp, để so người có trả lời bạn học AI với người không trả lời trên cùng một thước đo hiểu bài.
