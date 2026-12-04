"""Chặng 4 · Bước 2: số liệu cho chân dung 4 pro user và phần so với số đông.

Chạy từ thư mục gốc repo:  python tools/chang4_buoc1.py && python tools/chang4_buoc2.py
Chỉ in số đếm và mã tin, không in chữ người học.
"""
from pathlib import Path
import re
import sys
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
U = ["HV2CCF09", "HVFE6ABE", "HVE1F2C5", "HV2F457E"]
LV = {"coc_loc": 0, "ngoai_bai": 0, "bam_nut": 1, "dap_ngan": 1, "tu_hoi": 2, "hoi_sau": 3, "neu_y_rieng": 4}
pct = lambda k, m: f"{k}/{m} = {100 * k / m:.1f}%".replace(".", ",") if m else "—"

P = pd.read_csv(ROOT / "tools/out/chang4_axes.csv", index_col=0)
C = pd.read_csv(D / "05_tutor_chat.csv")
C = C[C.ma_hv.isin(P.index) & (C.thoi_diem_vn >= "2026-10-06")].copy()
s = C.cau_hoc_vien_viet.fillna("")
C["nut"] = s.str.startswith("giải thích giúp mình đoạn này trong bài giảng:") | (s.str.strip() == "Vì sao mình chọn sai câu này?")
C["nut3"] = s.str.startswith("Mình chưa rõ ý")
C["nhom"] = C.ma_hv.map(P.nhom)
ai = C.cau_ai_tra_loi.fillna("")

# ---- 1. Nhãn A của 4 pro user
X = pd.read_csv(ROOT / "work/4-pro-users/labels-A-pro.csv")
X["lv"] = X.nhan_A.map(LV)
print("== Nhãn A, 4 pro user ==")
print(pd.crosstab(X.ma_hv, X.nhan_A).reindex(U).to_string())
for u in U:
    x = X[X.ma_hv == u]
    print(f"  {u}: mức 3–4 {pct(int((x.lv >= 3).sum()), len(x))} · mức 0–1 {pct(int((x.lv <= 1).sum()), len(x))}")
print(f"  Cả 4: mức 3–4 {pct(int((X.lv >= 3).sum()), len(X))} · mức 0–1 {pct(int((X.lv <= 1).sum()), len(X))}")

# ---- 2. Mẫu 300 tin (nhãn Gemini, Chặng 3): pro so với nhóm khác
S = C.merge(pd.read_csv(ROOT / "work/3-labeling/labels.csv")[["ma_tin", "nhan_A"]], on="ma_tin")
S["lv"] = S.nhan_A.map(LV)
S["pro"] = S.nhom == "Học chủ động (pro)"
print("\n== Mẫu 300 tin (nhãn Gemini): mức chủ động theo nhóm ==")
for g, x in S.groupby("pro"):
    print(f"  {'pro' if g else 'không pro'}: {len(x)} tin từ {x.ma_hv.nunique()} người · mức 3–4 {pct(int((x.lv >= 3).sum()), len(x))}"
          f" · mức 0–1 {pct(int((x.lv <= 1).sum()), len(x))} · neu_y_rieng {pct(int((x.nhan_A == 'neu_y_rieng').sum()), len(x))}")

# ---- 3. Trả lời bạn học AI: lời hiện ra bao nhiêu thì được đáp lại
M = pd.read_csv(D / "06_ai_classmate_messages.csv")
M = M[M.ma_hv.isin(P.index) & (M.thoi_diem_vn >= "2026-10-06") & (M.agent != "Trợ giảng Snoop")]
rep = C[~C.nut & (C.kieu == "reply")]
print("\n== Đáp lời bạn học AI theo nhóm (mẫu số: số lời bạn học AI hiện ra) ==")
for g in ["Ghé qua", "Học đều", "Học chủ động (pro)"]:
    ids = P.index[P.nhom == g]
    shown, r = M.ma_hv.isin(ids).sum(), rep.ma_hv.isin(ids).sum()
    print(f"  {g}: {pct(int(r), int(shown))} · người có ≥3 lượt đáp liên tiếp trong 1 hội thoại: ", end="")
    rr = rep[rep.ma_hv.isin(ids)].sort_values("thoi_diem_vn")
    chain = rr.groupby("ma_hv").apply(lambda d: ((pd.to_datetime(d.thoi_diem_vn).diff() < pd.Timedelta("3min")).astype(int)
                                                .groupby((pd.to_datetime(d.thoi_diem_vn).diff() >= pd.Timedelta("3min")).cumsum()).sum().max() + 1) >= 3, include_groups=False)
    print(f"{int(chain.sum())}/{len(ids)}")

# ---- 4. Lỗi của AI thấy khi đọc 4 người, đếm trên toàn hệ thống
print("\n== Kiểu trả lời của AI trên toàn hệ thống (tin đã lọc, từ 06/10) ==")
refuse = ai.str.contains(r"chưa có căn cứ|chỉ trả lời trong phạm vi|không có căn cứ trong bài", regex=True)
tv = ~C.nut & ~C.nut3
print(f"  Từ chối/né (\"chưa có căn cứ\", \"chỉ trả lời trong phạm vi\"): {pct(int((refuse & tv).sum()), int(tv.sum()))} tin tự viết")
outside = ai.str.startswith("Phần này ngoài bài giảng")
slide_btn = s.str.startswith("giải thích giúp mình đoạn này trong bài giảng:")
print(f"  Câu gợi ý trên slide (nút bôi đen) mà AI mở đầu \"Phần này ngoài bài giảng\": {pct(int((outside & slide_btn).sum()), int(slide_btn.sum()))}")
quiz = C.dang_lam_bai.isin(["da_lam", "chua_lam", "dang_do"])
hijack = quiz & tv & ai.str.contains(r"^(?:Bạn ơi, )?(?:đáp án đúng là|Bạn chọn|Câu này bạn chọn|Chỗ bạn chọn)", regex=True, case=False)
print(f"  Tin tự viết khi đang có câu hỏi mở: {int((quiz & tv).sum())} · AI trả lời bằng đáp án câu hỏi mở thay vì câu được hỏi: {pct(int(hijack.sum()), int((quiz & tv).sum()))}"
      f" · từ {C[hijack].ma_hv.nunique()} người · ví dụ {C[hijack].ma_tin.head(6).tolist()}")
print(f"  Khuôn câu \"Mình chưa rõ ý …\" (nghi nút thứ ba, chưa có trong từ điển data): {int(C.nut3.sum())} tin, {C[C.nut3].ma_hv.nunique()} người")
greet = s.str.strip().str.lower().str.fullmatch(r"(chào bạn|chào|hi|hello|alo)[\s'\.!]*")
print(f"  Tin chào lặp: {int(greet.sum())} tin · người chào ≥3 lần: {int((C[greet].groupby('ma_hv').size() >= 3).sum())}")
same = C[tv].assign(k=s[tv].str.strip().str.lower()).groupby(["ma_hv", "k"]).size()
print(f"  Hỏi lại y nguyên một câu đã hỏi (≥2 lần): {int((same >= 2).sum())} cặp người×câu từ {same[same >= 2].index.get_level_values(0).nunique()} người")
pii = s.str.contains(r"\[SĐT\]|\[EMAIL\]", regex=True)
print(f"  Tin chứa SĐT/EMAIL (đã che): {int(pii.sum())} từ {C[pii].ma_hv.nunique()} người")
