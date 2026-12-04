"""Chặng 3 · Bước 7: phân bố nhãn trên mẫu 300 tin, kiểm Giả thuyết 2, vẽ biểu đồ "Trợ giảng AI".

Chạy từ thư mục gốc repo:  python tools/chang3_buoc7.py
In số liệu ra màn hình và ghi khối SVG vào tools/out/chart_muc_chu_dong.svg (để dán vào dashboard).
Không in hay ghi chữ của người học.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
LEVEL = {"coc_loc": 0, "ngoai_bai": 0, "bam_nut": 1, "dap_ngan": 1, "tu_hoi": 2, "hoi_sau": 3, "neu_y_rieng": 4}
LEVEL_NAME = ["0 · Không về bài", "1 · Bị động", "2 · Chủ động", "3 · Đào sâu", "4 · Kiến tạo"]
COLORS = ["#cbd5e1", "#fcd34d", "#93c5fd", "#2563eb", "#1e3a8a"]
TEXT_ON = ["#334155", "#78350f", "#1e3a8a", "#ffffff", "#ffffff"]
WIN = ("2026-10-06", "2026-12-01")


def is_button(s: pd.Series) -> pd.Series:
    return s.str.startswith("giải thích giúp mình đoạn này trong bài giảng:") | (s.str.strip() == "Vì sao mình chọn sai câu này?")


L = pd.read_csv(D / "01_learners.csv")
bad = set(L[L.nhom_lop.isin(["dev", "labcoach-k3", "(không ghi)"])].ma_hv)
C = pd.read_csv(D / "05_tutor_chat.csv")
C = C[~C.ma_hv.isin(bad)].copy()
C["t"] = pd.to_datetime(C.thoi_diem_vn)
C["nut"] = is_button(C.cau_hoc_vien_viet)
S = C.merge(pd.read_csv(ROOT / "work/3-labeling/labels.csv")[["ma_tin", "nhan_A", "nhan_B"]], on="ma_tin")
S["lv"] = S.nhan_A.map(LEVEL)
n = len(S)
pct = lambda k, m: f"{k}/{m} = {100 * k / m:.1f}%".replace(".", ",")

print(f"Mẫu: {n} tin, {S.ma_hv.nunique()} người, {S.t.min():%d/%m}–{S.t.max():%d/%m}")
print("\n== Nhãn A ==")
for k, v in S.nhan_A.value_counts().items():
    print(f"  {k:<12} {pct(v, n)}")
print("== Mức chủ động ==")
for k, v in S.lv.value_counts().sort_index().items():
    print(f"  {LEVEL_NAME[k]:<18} {pct(v, n)}")
print("== Nhãn B ==")
for k, v in S.nhan_B.value_counts().items():
    print(f"  {k:<24} {pct(v, n)}")
print(f"\nKiểm chéo bam_nut: mẫu câu nút {S.nut.sum()} tin, model gắn bam_nut {(S.nhan_A == 'bam_nut').sum()} tin, "
      f"khớp trên mẫu câu nút {((S.nhan_A == 'bam_nut') & S.nut).sum()}/{S.nut.sum()}")

# --- theo ngày học
bins = [0, 1, 2, 3, 4, 9, 30]
names = ["Ngày 1", "Ngày 2", "Ngày 3", "Ngày 4", "Ngày 5–9", "Ngày 10+"]
S["nh"] = pd.cut(S.ngay_hoc, bins, labels=names)
ct = pd.crosstab(S.nh, S.lv).reindex(columns=range(5), fill_value=0)
print("\n== Mức chủ động theo ngày học ==\n", ct)
d4 = S[S.ngay_hoc == 4]
print(f"Ngày 4: ngoai_bai {pct((d4.nhan_A == 'ngoai_bai').sum(), len(d4))}, từ {d4[d4.nhan_A == 'ngoai_bai'].ma_hv.nunique()} người")

# --- Giả thuyết 2: người có tin đào sâu (hoi_sau/neu_y_rieng) có quay lại nhiều hơn người chỉ bấm nút/đáp ngắn?
frames = []
for f, c in [("02_app_sessions", "thoi_diem_vn"), ("04_video_events", "thoi_diem_vn"), ("05_tutor_chat", "thoi_diem_vn"),
             ("07_notebook_entries", "tao_luc_vn"), ("08_notebook_events", "thoi_diem_vn")]:
    frames.append(pd.read_csv(D / f"{f}.csv", usecols=["ma_hv", c]).rename(columns={c: "t"}))
A = pd.concat(frames)
A = A[~A.ma_hv.isin(bad)]
A["t"] = pd.to_datetime(A.t)
A = A[(A.t >= WIN[0]) & (A.t < WIN[1])]
days = A.groupby("ma_hv").t.apply(lambda s: s.dt.date.nunique())
print(f"\nNgười hoạt động {WIN[0]}–30/11: {len(days)} · ≥2 ngày: {(days >= 2).sum()}")
P = S.groupby("ma_hv").agg(deep=("lv", lambda s: (s >= 3).any()),
                           passive=("nhan_A", lambda s: s.isin(["bam_nut", "coc_loc", "dap_ngan"]).all()), k=("lv", "size"))
P["nhom"] = P.apply(lambda r: "co_dao_sau" if r.deep else ("chi_bi_dong" if r.passive else "con_lai"), axis=1)
P = P[P.index.isin(days.index)]
P["quay_lai"] = days.reindex(P.index) >= 2
print("== GT2: quay lại (≥2 ngày hoạt động) theo nhóm, người có tin trong mẫu ==")
for g, x in P.groupby("nhom"):
    print(f"  {g:<12} {pct(int(x.quay_lai.sum()), len(x))} · TB {x.k.mean():.1f} tin trong mẫu/người")
Q = P[P.k <= 2]
print("  (chỉ người có ≤2 tin trong mẫu)")
for g, x in Q.groupby("nhom"):
    print(f"  {g:<12} {pct(int(x.quay_lai.sum()), len(x))}")

# --- Thẻ "dùng trợ giảng AI": ước tính bỏ thêm coc_loc / ngoai_bai
W = C[(C.t >= WIN[0]) & (C.t < WIN[1])]
self_users = W[~W.nut].ma_hv.nunique()
X = S[(S.t >= WIN[0]) & (S.t < WIN[1]) & ~S.nut]
only0 = X.groupby("ma_hv").nhan_A.agg(lambda s: s.isin(["coc_loc", "ngoai_bai"]).all())
est = round(self_users * (1 - only0.mean()))
print(f"\nThẻ 5: người có ≥1 tin tự viết {self_users}/589 · trong mẫu {len(only0)} người có tin tự viết, "
      f"{int(only0.sum())} người chỉ có coc_loc/ngoai_bai → ước tính cận dưới ≈ {est}/589 = {100 * est / 589:.1f}%")

# --- SVG: thanh 100% xếp chồng
rows = [("Toàn mẫu", S.lv.value_counts().reindex(range(5), fill_value=0).tolist())] + \
       [(nm, ct.loc[nm].tolist()) for nm in names]
X0, Wd, H, gap, top = 110, 880, 24, 10, 34
out = [f'<svg viewBox="0 0 1080 {top + len(rows) * (H + gap) + 4}" class="w-full h-auto">']
x = X0
for i, nm in enumerate(LEVEL_NAME):  # chú thích
    out.append(f'<rect x="{x}" y="8" width="11" height="11" rx="2" fill="{COLORS[i]}"/>'
               f'<text x="{x + 16}" y="17" font-size="11" fill="#334155">{nm}</text>')
    x += 150
for r, (label, vals) in enumerate(rows):
    y = top + r * (H + gap)
    tot = sum(vals)
    w = "700" if r == 0 else "400"
    out.append(f'<text x="{X0 - 8}" y="{y + 16}" text-anchor="end" font-size="11.5" font-weight="{w}" fill="#334155">{label}</text>')
    x = X0
    for i, v in enumerate(vals):
        if not v:
            continue
        ww = Wd * v / tot
        out.append(f'<rect x="{x:.1f}" y="{y}" width="{ww:.1f}" height="{H}" fill="{COLORS[i]}"/>')
        if ww > 34:
            out.append(f'<text x="{x + ww / 2:.1f}" y="{y + 16}" text-anchor="middle" font-size="10.5" font-weight="600" '
                       f'fill="{TEXT_ON[i]}">{round(100 * v / tot)}%</text>')
        x += ww
    out.append(f'<text x="{X0 + Wd + 8}" y="{y + 16}" font-size="10.5" fill="#64748b">n = {tot}</text>')
out.append("</svg>")
(ROOT / "tools/out").mkdir(exist_ok=True)
(ROOT / "tools/out/chart_muc_chu_dong.svg").write_text("\n".join(out), encoding="utf-8")
print("\nĐã ghi tools/out/chart_muc_chu_dong.svg")
