# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

Tính bằng `tools/chang4_buoc1.py`, giữ đúng quy ước Chặng 2: lọc `dev`, `labcoach-k3`, `(không ghi)`; cửa sổ `06/10–30/11`; **người hoạt động** = có dấu vết ở 02/04/05/07/08 (**589** người).

Hai trục chia:
- **Độ đều đặn:** `so_ngay` = số ngày khác nhau có dấu vết (trung vị 2, p75 là 4).
- **Mức chủ động:** `tin_tu_viet` = tin ở 05 **không** khớp hai mẫu câu nút bấm; `tra_loi_ban_hoc_ai` = tin tự viết có `kieu` là `reply`/`mention`; `y_da_viet` = số ý viết trong Sổ hiểu bài (07).

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | `so_ngay ≤ 2` | 303 | 51,4% |
| Học đều | `so_ngay ≥ 3` và chưa đạt điều kiện chủ động | 214 | 36,3% |
| Học chủ động (pro) | `so_ngay ≥ 3` **và** (`tin_tu_viet ≥ 5` **hoặc** `tra_loi_ban_hoc_ai ≥ 3` **hoặc** `y_da_viet ≥ 1`) | 72 | 12,2% |

**Vì sao chọn ngưỡng này:** chọn `≥ 3 ngày` thay vì `≥ 2` vì 2 ngày còn gồm người vào học một buổi rồi qua đêm. `≥ 5 tin tự viết` gần p90 của trục (6 tin), nên tách được nhóm nhỏ chủ động nhất. Khi thử ngưỡng khác, số người nhóm pro dao động từ 55 (`≥4 ngày, ≥5 tin`) đến 100 (`≥2 ngày, ≥3 tin`).

**Pro lọt vào theo điều kiện nào:** 61 người do `≥ 5 tin tự viết`, 18 người do `≥ 3 lần trả lời bạn học AI`, 19 người do viết Sổ (11 người trong đó chỉ lọt nhờ Sổ). Có **13 người "Ghé qua" hỏi dồn ≥ 5 tin tự viết** chỉ trong 1–2 ngày. Họ chủ động nhưng không quay lại, nên không xếp vào pro.

**Kiểm nhóm pro không lẫn tài khoản test, UAT, nội bộ:**
- Nhóm lớp: 71 người thuộc `AI20K Level 3-4`, 1 người thuộc `3B` (`K4`). Không còn `dev`, `labcoach-k3` hay `(không ghi)`. Ngày tạo tài khoản đều nằm trong đợt nhập lớp hàng loạt (71 người ngày 05/11, 1 người ngày 10/09).
- Tin thử hệ thống: trong 800 tin tự viết của nhóm, chỉ 10 tin có dạng `hi`, `ok`, `test`, `abc`…, rải ở 6 người. Không ai có quá nửa tin là thử, trừ `HVBE2A01` (chỉ có 1 tin AI, lọt vào pro nhờ Sổ và 10 ngày hoạt động). Trong mẫu 300 tin đã gắn nhãn ở Chặng 3 có 114 tin của nhóm pro, 6 tin trong đó là `ngoai_bai`.
- "Nhiều" vì bấm nút: không ảnh hưởng, vì điều kiện chia chỉ đếm tin tự viết. Tin bấm nút chiếm 22,6% tin của nhóm pro.
- Tin rất ngắn: 4 người có trên 60% tin tự viết dài ≤ 3 chữ (`HV5AF5F2`, `HV9E87E0`, `HVBE2A01`, `HVC41B42`). Đây là dấu hiệu "nhắn nhiều chưa chắc sâu", cần đọc ở Bước 2.
- Treo tab hoặc video chạy nền: 12 người có trên 300 dòng video trong một ngày hoặc trên 85% lần ghi do chuyển tab (`hidden`): `HV197BB0`, `HV2112A6`, `HV25663C`, `HV2F457E`, `HV32F23B`, `HV5AF5F2`, `HV8303D9`, `HV9484CD`, `HVB44ADA`, `HVC133F0`, `HVD943A5`, `HVDEC27B`. Vẫn giữ họ trong nhóm vì điều kiện pro dựa trên AI và Sổ, không dựa trên video. Riêng số video xem hết của họ thì đọc thận trọng. Tài khoản dị thường `HV0C9965` (gắn cờ từ Chặng 2) rơi vào nhóm Học đều, không ở nhóm pro.

## So sánh ba tính năng giữa các nhóm

Ô có dấu * là hệ quả của chính định nghĩa nhóm (vòng lặp), **không dùng làm kết luận**. Phép so công bằng nhất là cột **Video**, vì video không dùng để chia nhóm.

| Nhóm | Video (số video xem hết…) | Trợ giảng AI (tin tự viết, trả lời bạn học AI…) | Sổ hiểu bài (mẫu số: người của nhóm hoạt động từ 17/11) |
|---|---|---|---|
| Ghé qua (303) | 11,9% xem hết ≥ 1 video (36/303) · cặp xem hết 10,5% (120/1.147) · TB 0,4 video xem hết/người · TB 81% lần ghi do chuyển tab | 17,8% có tin tự viết (54/303) · TB 0,7 tin · 10,9% tin là bấm nút (25/230) · 2,0% có trả lời bạn học AI | mở sổ 36,6% (30/82) · viết ≥ 1 ý 7,3% (6/82) |
| Học đều (214) | 52,8% xem hết ≥ 1 video (113/214) · cặp xem hết **48,8%** (1.222/2.505) · TB 5,7 video (trung vị 1) · 70% chuyển tab | 24,8% có tin tự viết (53/214) · TB 0,5 tin* · **71,5% tin là bấm nút** (266/372) · 4,7% có trả lời bạn học AI | mở sổ 29,2% (49/168) · viết ≥ 1 ý 0%* |
| Học chủ động (pro) (72) | 81,9% xem hết ≥ 1 video (59/72) · cặp xem hết **58,9%** (753/1.279) · TB 10,5 video (trung vị 6) · 59% chuyển tab | 95,8% có tin tự viết* · TB 11,1 tin* · 22,6% tin là bấm nút (234/1.034) · 45,8% có trả lời bạn học AI | mở sổ 53,1% (34/64) · viết ≥ 1 ý 29,7%* (19/64) |

**Đọc bảng:**
- **Video (không vòng lặp):** pro và Học đều cùng quay lại ≥ 3 ngày, nhưng pro xem hết **58,9%** cặp video so với **48,8%**, chênh 10 điểm. Pro cũng ít chuyển tab hơn (59% so với 70%). Đây là tương quan, chưa phải nhân quả: người chăm có thể vừa xem kỹ vừa hỏi nhiều.
- **Cách dùng AI khác về kiểu, không chỉ về lượng:** nhóm Học đều có gửi tin, nhưng 71,5% là bấm nút sẵn, còn ở pro tỷ lệ này chỉ 22,6%. Tỷ lệ bấm nút không nằm trong điều kiện chia, nên đây là khác biệt thật về hành vi.
- **Sổ hiểu bài:** việc mở sổ (không dùng để chia) cũng cao hơn ở pro (53,1% so với 29,2–36,6%).
- **Chưa biết:** "chủ động" chưa có nghĩa là "sâu". Bước 2 sẽ gắn nhãn A cho toàn bộ tin của 4 pro user để kiểm điều này.

## Chân dung 4 pro user (mỗi người đọc 2)

**Cách chọn:** chọn 4 trong 72 pro user sao cho mỗi người lọt vào nhóm theo một con đường khác nhau. Cả 4 đều thuộc `AI20K Level 3-4`, tạo tài khoản trong đợt nhập lớp 05/11, không phải tài khoản test.
- `HV2CCF09`: trả lời bạn học AI nhiều nhất hệ thống (30 lần).
- `HVFE6ABE`: viết Sổ hiểu bài nhiều nhất (19 ý), xem hết 53 video.
- `HVE1F2C5`: đều đặn (12 ngày), vừa hỏi Snoop vừa trả lời bạn học AI.
- `HV2F457E`: nhắn nhiều nhất (48 tin tự viết) nhưng bị gắn cờ treo tab ở Bước 1 (94% lần ghi video do chuyển tab). Chọn để kiểm "nhắn nhiều có phải học sâu không".

**Cách đọc và gắn nhãn:** đọc toàn bộ 172 tin của 4 người ở file 05 (kèm lời AI đang được trả lời và câu AI đáp), cùng dấu vết video (04) và Sổ hiểu bài (07, 08). Bộ nhãn A được gắn cho **mọi tin** bằng Claude Opus 5.5, theo đúng codebook và luật phân xử của Chặng 3, lưu ở [`4-pro-users/labels-A-pro.csv`](4-pro-users/labels-A-pro.csv) (chỉ có mã tin và nhãn). Kiểm chéo với nhãn Gemini của Chặng 3 trên 31 tin trùng mẫu 300: khớp **24/31**. Ở 4 trong 7 tin lệch, Gemini gắn `neu_y_rieng` cho câu đáp ngắn không có lý do, còn mình gắn `dap_ngan` theo luật 8. Số liệu tính bằng `tools/chang4_buoc2.py`.

**Mức chủ động** = 0 (`coc_loc`, `ngoai_bai`) · 1 (`bam_nut`, `dap_ngan`) · 2 (`tu_hoi`) · 3 (`hoi_sau`) · 4 (`neu_y_rieng`).

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HV2CCF09` | 5 ngày (10–17/11), 6 phiên, trung vị 20', dài nhất 72'. Học dồn hai buổi: sáng 11/11 (ngày học 3, 5) và tối 15/11 (ngày 8). Xem tuần tự, không tua, không tăng tốc; 21/24 video xem hết. | Gần như không tự hỏi (2 câu). 30/38 tin là **đáp lời Ducky và Naveen** ngay dưới video, theo chuỗi 3–6 lượt về cùng một ý (ngưỡng chất lượng, workflow hay agent, idempotency). | 38 tin · mức 0: 1 · mức 1: 23 (`dap_ngan` 23) · mức 2: 2 · mức 3: 2 · mức 4: 10. Sâu (3–4): **31,6%**. | **Sâu một phần.** Phần lớn lượt đáp là một câu ngắn ("có thể là cả hai"), nhưng khi bị bạn học AI hỏi "cụ thể là gì" thì người này đi tiếp và nêu lý do: T01003→T01004→T01005, T01440→T01441. | Để **hiểu**. Không bấm nút, không xin đáp án; có lúc nói "mình ko biết" (T01420) rồi đọc lời Snoop giải. | T00978 ✓ đúng cả hai ý. **T00980 ✗ đọc nhầm** (người học chọn B, Snoop bảo "đúng là B chứ không phải C"). T01011 ✓ rõ. T01422 ✓ đúng hướng, nói rõ phần bài chưa giảng. T01441 ✓. | Claude (lần 1); Hưng soát |
| `HVFE6ABE` | 15 ngày (9–25/11), 30 phiên, trung vị 18'. Học sáng sớm và tối khuya. Xem tuần tự ngày 1→12, có tua lại 93 lần, không tăng tốc; 53/57 video xem hết. Sổ hiểu bài: 19 ý ngày 1–2 trong 2 buổi 24–25/11, nhờ nhận xét 29 lần, nghe lại 10 lần. | Tuần đầu tự hỏi "vì sao", xin ví dụ (T00830–T00834, T00904). Từ 15/11 phần lớn là **bấm câu gợi ý trên slide** và nút "Vì sao mình chọn sai" (26/37 tin; cả kỳ 30/51 tin là `bam_nut`). | 51 tin · mức 0: 0 · mức 1: 31 (`bam_nut` 30) · mức 2: 9 · mức 3: 5 · mức 4: 6. Sâu: **21,6%**. | **Sâu nhưng ở chỗ khác.** Trong chat chủ yếu bấm nút. Độ sâu nằm ở các so sánh tự nghĩ (T01491: tin nhắn người với người so với gọi AI; T01681: Agent Card như thẻ sinh viên) và ở **Sổ hiểu bài**. Bản viết Sổ để lộ hai chỗ hiểu sai mà chat không thấy (knowledge cutoff là "giới hạn token đầu ra"; model "có memory"), Snoop đã chỉ ra đúng. | Để **hiểu**: bấm nút sau câu sai để xem vì sao, rồi viết lại ý bằng lời mình trong Sổ. | **T00834 ✗ từ chối nhầm**: xin ví dụ chi phí chìm và hiệu ứng neo vừa giảng, Snoop bảo bài "chỉ giới thiệu lớp học". **T00972 ✗ lạc đề**: Cụt đáp bằng câu chào đầu video. T01491 ✓ trả lời đúng điều hỏi. **T01707 ✗ không trả lời câu hỏi**: hỏi confusion matrix, Snoop nhắc lại đáp án câu hỏi đang mở. T01681 ✓. | Claude (lần 1); Hưng soát |
| `HVE1F2C5` | 12 ngày (9–30/11), 47 phiên, trung vị chỉ 4', dài nhất 151'. Vào ra nhiều, chủ yếu ban ngày. Video ngày 1–5 và 10; 15/21 video xem hết; 49% lần ghi do chuyển tab. | Phản biện ví dụ trên slide và tự viết lại prompt (T00846, T00847). Xin ví dụ (few-shot, capabilities, lọc kết quả công cụ). Hay **đẩy câu của bạn học AI sang Snoop** ("nhờ thầy trả lời nhé", T00901, T01141). | 34 tin · mức 0: 3 · mức 1: 13 (`dap_ngan` 10, `bam_nut` 3) · mức 2: 6 · mức 3: 8 · mức 4: 4. Sâu: **35,3%**, cao nhất trong 4 người. | **Sâu thật nhưng hay bị chặn.** Có `hoi_sau` thật ("tôi không hiểu câu hỏi lắm, bạn nói kĩ hơn"), có tự nêu ví dụ. Nhưng 3 lần xin ví dụ liên tiếp không được đáp (T01725–T01728). | Để **hiểu**: xin ví dụ, xin giải thích lại; chuyển câu khó cho Snoop thay vì đoán. | T00846 ✓ góp ý cụ thể bản viết lại. **T00976 ✗ từ chối nhầm**: capabilities là một trong năm phần của system prompt của chính ngày đó (Snoop tự nói vậy ở T00928 với người khác), nhưng ở đây bảo "bài hôm nay chưa nói tới". T01141 ✗ từ chối vì "bài mới dừng ở 00:45". **T01728 ✗ lặp**: 4 lần hỏi xin ví dụ, 4 lần Snoop nhắc lại đáp án câu hỏi đang mở. T01730 ✓. | Claude (lần 1); Hoàn soát |
| `HV2F457E` | 15 ngày (10–28/11), 40 phiên, trung vị **0'** (mở rồi rời ngay), chủ yếu tối. Mở 17 video nhưng chỉ xem hết 4; **94%** lần ghi video do chuyển tab; ít tua. | Hỏi định nghĩa cơ bản (AI, LLM, API, MCP), hỏi lại **y nguyên** cùng câu 2–3 lần (T01382–T01384, T01385–T01391). Xin file bài giảng, xin gửi qua email, gửi số điện thoại, hỏi model gì (T01321–T01336, T02133). Chào lặp 5 lần. | 49 tin · mức 0: 15 (`coc_loc` 8, `ngoai_bai` 7) · mức 1: 3 · mức 2: 29 · mức 3: 2 · mức 4: 0. Sâu: **4,1%**. | **Chỉ nhắn nhiều.** Nhiều tin nhất nhóm pro nhưng gần như không có tin đào sâu hay nêu ý; 31% tin không về bài. Lọt vào pro chỉ vì đếm tin tự viết. | Để **lấy nội dung**: xin tóm tắt, xin file, hỏi lại định nghĩa thay vì xem video (xem hết 4/17). | T00918 ✗ hỏi máy tính tay có là AI không, Snoop đáp như đang làm câu hỏi trắc nghiệm. T00987 ✓ ví dụ đời sống rõ. **T00991 ~** đúng nội dung nhưng mở đầu "Bạn chọn B là đúng rồi", lạc ngữ cảnh. T01230 ✓. T01336 ✓ không gửi email nhưng tóm tắt ngay. | Claude (lần 1); Hoàn soát |

**Tổng 4 người:** 172 tin, mức 3–4 là **21,5%** (37/172), mức 0–1 là **51,7%**. Ba trên bốn người dùng AI để hiểu và có tin đào sâu thật. Người thứ tư nhắn nhiều nhất nhưng không sâu, nên định nghĩa pro hiện tại (≥ 5 tin tự viết) cần thêm điều kiện loại tin `coc_loc` và tin hỏi lặp.

> Cột "Người đọc": Claude đọc và gắn nhãn lần 1. Theo phân công ở `TEAM.md`, Hưng và Hoàn mỗi người cần mở lại log của 2 người và sửa nhãn nếu không đồng ý.

## So với số đông

| Hành vi | Pro (72) | Học đều (214) | Ghé qua (303) | Nguồn |
|---|---|---|---|---|
| Lời bạn học AI hiện ra được đáp lại | **4,7%** (155/3.302) | 0,2% (10/5.311) | 0,3% (2/768) | 05 `kieu=reply` (bỏ tin nút) / 06 (bỏ Snoop) |
| Người có chuỗi ≥ 3 lượt đáp liên tiếp (cách nhau < 3') | **10/72** | 0/214 | 0/303 | 05 |
| Tin mức 3–4 trong mẫu 300 tin (nhãn Gemini, Chặng 3) | **23,1%** (36/156) | 15,7% (14/89, gộp Học đều và Ghé qua) | | `labels.csv` |
| Tin mức 0–1 trong mẫu 300 tin | 38,5% | 69,7% (gộp hai nhóm) | | `labels.csv` |

- **Điều pro làm mà nhóm khác gần như không làm:** **đáp lời bạn học AI thành chuỗi**. Nhóm Học đều thấy 5.311 lời của Ducky, Naveen, Cụt, Dino hiện ra nhưng chỉ đáp 10 lần. Ở nhóm pro, chính các chuỗi này đẩy câu trả lời từ ngắn sang có lý do (xem Insight 1).
- **Có dạy được qua thiết kế không:** có thể. Lời bạn học AI đang hiện như một dòng chat thụ động, không có nút đáp, không đợi người học. Hai chuỗi đáp tốt nhất (T01003–T01005, T01729–T01730) đều bắt đầu từ cùng một câu hỏi của Ducky, ở hai người khác nhau. Nghĩa là câu hỏi đó "kéo" được người học. Có thể thử đưa vài câu hỏi như vậy thành điểm dừng có nút "mình nghĩ là…" cho nhóm Học đều, thay cho câu gợi ý bấm sẵn mà họ đang dùng (71,5% tin của nhóm Học đều là bấm nút).
- **Pro vẫn giống số đông ở một chỗ:** nửa số tin của họ vẫn bị động (51,7% ở 4 người đọc kỹ). Khác biệt nằm ở vài chuỗi sâu, không phải ở mọi tin.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1. **Pro user sâu lên khi bạn học AI hỏi vặn "cụ thể là gì", không phải khi họ tự hỏi.** Lượt đầu thường là một câu chung chung, lượt sau mới có lý do và so sánh:
   - `HV2CCF09`: T01003 (chỉ nói hai việc có "mức độ quan trọng khác nhau") → T01004 → T01005 ("vừa mất tiền, mất khách nữa").
   - `HVE1F2C5` với **cùng câu hỏi của Ducky**: T01729 ("mức ảnh hưởng, thiệt hại khác nhau") → T01730 (so hoàn phí mất tiền với tra đơn sửa dễ).
   - Thêm: `HVE1F2C5` T00898 → T00899; `HV2CCF09` T01440 → T01441.

   Trên toàn hệ thống, nhóm pro đáp 4,7% lời bạn học AI, các nhóm khác 0,2–0,3%. 10/72 pro có chuỗi ≥ 3 lượt, các nhóm khác không ai có.
2. **Khi pro user hỏi đúng câu cần hỏi, Snoop hay chặn họ lại**, bằng hai kiểu lỗi:
   - **Từ chối nhầm**, bảo "chưa có căn cứ" hoặc "chỉ giới thiệu lớp học" với nội dung vừa giảng: T00834 (`HVFE6ABE`), T00976 (`HVE1F2C5`).
   - **Trả lời đáp án câu hỏi đang mở** thay vì câu được gõ: T01707 (`HVFE6ABE`), T01725 và T01728 (`HVE1F2C5`), T00991 (`HV2F457E`).

   Đếm toàn hệ thống: 8,0% tin tự viết (88/1.105) nhận câu né kiểu "chưa có căn cứ / chỉ trả lời trong phạm vi". Trong 79 tin tự viết gửi lúc đang có câu hỏi mở, đọc lại thì 8 tin bị trả lời bằng đáp án thay vì điều được hỏi, ở 6 người. 34,3% câu gợi ý trên chính slide (145/423) bị Snoop mở đầu bằng "Phần này ngoài bài giảng". Đây đúng là kiểu câu hỏi tốt nhất của nhóm pro (xin ví dụ, hỏi khái niệm liên quan), nên lỗi này rơi đúng vào người dùng AI sâu nhất.

**Quan sát chưa đủ thành insight (mới thấy ở 1 người):** Sổ hiểu bài để lộ chỗ hiểu sai mà chat không thấy. `HVFE6ABE` viết sai hai khái niệm ngày 1 và Snoop chỉ ra đúng, trong khi các tin chat cùng chủ đề của người này đều là bấm nút. Cần thêm người viết Sổ để kiểm (cả nhóm pro chỉ 19 người viết).

**Đề xuất cho sản phẩm:** sửa hai luật của Snoop trước khi đầu tư thêm tính năng AI mới. (1) Khi người học **tự gõ** câu hỏi lúc đang có câu hỏi mở, trả lời câu được gõ; chỉ dùng đáp án câu hỏi mở khi câu gõ nhắc tới nó. (2) Câu gợi ý trên slide và khái niệm đã giảng ở bài hiện tại hay bài trước không bao giờ bị gắn "ngoài bài" hay "chưa có căn cứ". Đo bằng một bộ kiểm khoảng 30 ca lấy từ chính các mã tin trên, trước và sau khi sửa.

**Sự kiện còn thiếu:** **nguồn của mỗi tin gửi AI** (`nguon_tin`: gõ tay / nút bôi đen slide / nút "Vì sao mình chọn sai" / nút khác / dán). Hiện phải đoán bằng mẫu câu, và khi đọc đã gặp hai chỗ đoán không chắc: một khuôn câu "Mình chưa rõ ý …" ở 5 người không có trong từ điển data (nghi là nút thứ ba), và câu gợi ý trên slide được dán nguyên văn vào ô chat (T01425). Thiếu trường này thì số "tin tự viết", điều kiện chia nhóm pro và cả nhãn `bam_nut` đều có sai số không đo được.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ.** Sản phẩm có giữ được khoảng một phần ba người học xem bài thật trước buổi lớp, và người dùng AI chủ động xem kỹ hơn. Nhưng log không ghi người học có trả lời đúng không, nên chưa chứng minh được là họ *hiểu* bài. AI đáng đầu tư tiếp **có điều kiện**: sửa lỗi chặn nhầm câu hỏi trước, chưa nên mở rộng.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **36,8%** (217/589) người hoạt động đạt giá trị cốt lõi | Xem thực ≥ 80% độ dài ít nhất 1 video (gộp đoạn trùng trong `cac_doan_da_xem`, không tính tua tới cuối) **hoặc** viết và nhờ nhận xét ≥ 1 ý trong Sổ hiểu bài. Tính ở Chặng 2, North Star. | 589 người hoạt động 06/10–30/11 (có dấu vết ở 02/04/05/07/08), đã lọc `dev`, `labcoach-k3`, `(không ghi)` |
| **58,9%** cặp video được xem hết ở nhóm pro, so với **48,8%** ở nhóm Học đều | Cặp `ma_hv × video` có tổng đoạn phát gộp trùng ≥ 80% `do_dai_giay`. Pro và Học đều cùng có ≥ 3 ngày hoạt động; khác nhau ở chỗ pro chủ động với AI hoặc Sổ. Video không dùng để chia nhóm nên phép so không vòng lặp. Đây là tương quan, chưa phải nhân quả. | 1.279 cặp của 72 người pro (753 xem hết) · 2.505 cặp của 214 người Học đều (1.222 xem hết) |
| **18,0%** (54/300) tin gửi AI là đào sâu hoặc nêu ý riêng | Tin có nhãn A là `hoi_sau` hoặc `neu_y_rieng` (mức 3–4), nhãn do Gemini Flash gắn ở Chặng 3, theo codebook bộ nhãn A. Ngay cả 4 pro user đọc kỹ ở Bước 2 cũng chỉ có 21,5% (37/172) tin ở mức này. | Mẫu ngẫu nhiên 300 tin (`random_state=2026`) từ 2.049 tin chat đã lọc |

**Đọc ba số cùng nhau:**
- Video đang làm phần việc chính: một phần ba người hoạt động xem trọn ít nhất một bài.
- AI có liên quan tới việc xem kỹ hơn (số 2), nhưng phần lớn cuộc trò chuyện với AI vẫn nông (số 3).
- Ở chỗ người học hỏi sâu nhất, Snoop còn hay chặn nhầm (Bước 2, Insight 2). Vì vậy nên sửa chất lượng trả lời trước khi mở rộng.

**Một đề xuất cho đội sản phẩm:** dành chu kỳ tới để **sửa Snoop thay vì thêm tính năng AI mới**, tức hai luật ở Bước 2:
- Khi người học tự gõ câu hỏi lúc đang có câu hỏi mở, trả lời đúng câu được gõ.
- Không gắn "ngoài bài" hay "chưa có căn cứ" cho câu gợi ý trên slide và khái niệm đã giảng. Hiện 34,3% câu gợi ý trên slide (145/423) và 8,0% tin tự viết (88/1.105) dính lỗi kiểu này.

Đo trước và sau bằng bộ kiểm khoảng 30 ca lấy từ các mã tin ở Bước 2. Song song, thử cho nhóm Học đều một điểm dừng để đáp câu hỏi của bạn học AI: đây là hành vi riêng của nhóm pro (đáp 4,7% so với 0,2%).

**Một điều tracking còn thiếu:** **kết quả trả lời câu hỏi bật lên giữa video**, là một sự kiện `quiz_answered` gồm `ma_hv`, `video`, `ma_cau`, `dap_an_chon`, `dung_sai`, `lan_thu`, `thoi_diem_vn`. Hiện chỉ thấy người trả lời *sai* khi họ bấm "Vì sao mình chọn sai câu này?" (105 tin). Trả lời đúng không để lại dấu vết nào (đã ghi ở Chặng 1). Có sự kiện này mới đo được "hiểu bài trước buổi lớp": tỷ lệ đúng ở lần đầu, và tỷ lệ đó có tăng sau khi hỏi Snoop không. Đó là con số trả lời thẳng câu hỏi của sếp.
