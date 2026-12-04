"""Chặng 4 · Bước 1: đếm các trục hành vi cho từng người hoạt động, chia nhóm, so ba tính năng.

Chạy từ thư mục gốc repo:  python tools/chang4_buoc1.py
In số liệu ra màn hình và ghi bảng tổng hợp theo người (không có chữ người học) vào tools/out/chang4_axes.csv.
Quy ước giữ như Chặng 2: lọc dev / labcoach-k3 / (không ghi); cửa sổ 06/10–30/11; người hoạt động = có dấu vết ở 02/04/05/07/08.
"""
from pathlib import Path
import sys
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
OUT = ROOT / "tools/out"
WIN = ("2026-10-06", "2026-12-01")
NB_LAUNCH = "2026-11-17"


def in_win(df, col="t"):
    df[col] = pd.to_datetime(df[col])
    return df[(df[col] >= WIN[0]) & (df[col] < WIN[1])]


def is_button(s):
    return s.str.startswith("giải thích giúp mình đoạn này trong bài giảng:") | (s.str.strip() == "Vì sao mình chọn sai câu này?")


L = pd.read_csv(D / "01_learners.csv")
bad = set(L[L.nhom_lop.isin(["dev", "labcoach-k3", "(không ghi)"])].ma_hv)

# ---------- người hoạt động & số ngày hoạt động (độ đều đặn)
frames = []
for f, c in [("02_app_sessions", "thoi_diem_vn"), ("04_video_events", "thoi_diem_vn"), ("05_tutor_chat", "thoi_diem_vn"),
             ("07_notebook_entries", "tao_luc_vn"), ("08_notebook_events", "thoi_diem_vn")]:
    frames.append(pd.read_csv(D / f"{f}.csv", usecols=["ma_hv", c]).rename(columns={c: "t"}))
A = in_win(pd.concat(frames))
A = A[~A.ma_hv.isin(bad)]
P = pd.DataFrame(index=sorted(A.ma_hv.unique()))
P.index.name = "ma_hv"
P["so_ngay"] = A.groupby("ma_hv").t.apply(lambda s: s.dt.date.nunique())
P["so_tuan"] = A.groupby("ma_hv").t.apply(lambda s: s.dt.to_period("W").nunique())
P["ngay_dau"] = A.groupby("ma_hv").t.min().dt.date
P["active_tu_17_11"] = A[A.t >= NB_LAUNCH].groupby("ma_hv").size().reindex(P.index).notna()

# ---------- video: số video xem hết (gộp đoạn trùng >= 80%), số video mở, tỷ lệ hidden
V = pd.read_csv(D / "03_videos.csv").dropna(subset=["do_dai_giay"]).set_index("video").do_dai_giay
E = in_win(pd.read_csv(D / "04_video_events.csv").rename(columns={"thoi_diem_vn": "t"}))
E = E[~E.ma_hv.isin(bad)]


def covered(segs):
    iv = []
    for s in segs.dropna():
        for p in str(s).split(";"):
            if "-" in p:
                a, b = p.split("-", 1)
                try:
                    iv.append((float(a), float(b)))
                except ValueError:
                    pass
    iv.sort()
    tot, cur = 0.0, None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur:
                tot += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur:
        tot += cur[1] - cur[0]
    return tot


pairs = E[E.video.isin(V.index)].groupby(["ma_hv", "video"]).cac_doan_da_xem.apply(covered).reset_index(name="giay")
pairs["pct"] = pairs.giay / pairs.video.map(V)
pairs["xem_het"] = pairs.pct >= 0.8
P["video_mo"] = E.groupby("ma_hv").video.nunique().reindex(P.index).fillna(0).astype(int)
P["video_xem_het"] = pairs.groupby("ma_hv").xem_het.sum().reindex(P.index).fillna(0).astype(int)
P["giay_xem"] = pairs.groupby("ma_hv").giay.sum().reindex(P.index).fillna(0)
fl = E[E.su_kien == "video_segments_flushed"]
P["ty_le_hidden"] = (fl.ly_do_ghi == "hidden").groupby(fl.ma_hv).mean().reindex(P.index)
P["dong_video"] = E.groupby("ma_hv").size().reindex(P.index).fillna(0).astype(int)
P["max_dong_video_1_ngay"] = E.groupby(["ma_hv", E.t.dt.date]).size().groupby("ma_hv").max().reindex(P.index).fillna(0).astype(int)

# ---------- trợ giảng AI: tin tự viết, tin bấm nút, trả lời bạn học AI
C = in_win(pd.read_csv(D / "05_tutor_chat.csv").rename(columns={"thoi_diem_vn": "t"}))
C = C[~C.ma_hv.isin(bad)].copy()
C["nut"] = is_button(C.cau_hoc_vien_viet.fillna(""))
C["tu_viet"] = ~C.nut
P["tin_tu_viet"] = C[C.tu_viet].groupby("ma_hv").size().reindex(P.index).fillna(0).astype(int)
P["tin_bam_nut"] = C[C.nut].groupby("ma_hv").size().reindex(P.index).fillna(0).astype(int)
P["tra_loi_ban_hoc_ai"] = C[C.tu_viet & C.kieu.isin(["reply", "mention"])].groupby("ma_hv").size().reindex(P.index).fillna(0).astype(int)
P["ngay_co_tin_tu_viet"] = C[C.tu_viet].groupby("ma_hv").t.apply(lambda s: s.dt.date.nunique()).reindex(P.index).fillna(0).astype(int)
M = in_win(pd.read_csv(D / "06_ai_classmate_messages.csv").rename(columns={"thoi_diem_vn": "t"}))
P["loi_ban_hoc_ai_hien"] = M.groupby("ma_hv").size().reindex(P.index).fillna(0).astype(int)

# ---------- Sổ hiểu bài
N = pd.read_csv(D / "07_notebook_entries.csv")
N = N[~N.ma_hv.isin(bad)]
P["y_da_viet"] = N.groupby("ma_hv").size().reindex(P.index).fillna(0).astype(int)
P["lan_nho_nhan_xet"] = N.groupby("ma_hv").so_lan_nho_nhan_xet.sum().reindex(P.index).fillna(0).astype(int)
NE = pd.read_csv(D / "08_notebook_events.csv")
NE = NE[~NE.ma_hv.isin(bad)]
P["mo_so"] = NE[NE.su_kien == "so_hieu_bai_opened"].groupby("ma_hv").size().reindex(P.index).fillna(0).astype(int)

P = P.join(L.set_index("ma_hv")[["nhom_lop", "khoa"]])

pct = lambda k, m: f"{k}/{m} = {100 * k / m:.1f}%".replace(".", ",")
n = len(P)
print(f"Người hoạt động 06/10–30/11 (đã lọc): {n}")
print("\n== Phân bố từng trục ==")
for c in ["so_ngay", "so_tuan", "video_xem_het", "tin_tu_viet", "tra_loi_ban_hoc_ai", "ngay_co_tin_tu_viet", "y_da_viet"]:
    q = P[c].quantile([.25, .5, .75, .9, .95, .99]).round(1).tolist()
    print(f"  {c:<22} =0: {(P[c] == 0).sum():>3}  p25/50/75/90/95/99: {q}  max {P[c].max()}")
for k in [1, 2, 3, 4, 5, 7, 10]:
    print(f"  so_ngay >= {k:>2}: {(P.so_ngay >= k).sum()}")
for k in [1, 3, 5, 10, 20]:
    print(f"  tin_tu_viet >= {k:>2}: {(P.tin_tu_viet >= k).sum()}   tra_loi_ban_hoc_ai >= {k:>2}: {(P.tra_loi_ban_hoc_ai >= k).sum()}")
print("\n== Top 15 theo tin tự viết ==")
print(P.sort_values("tin_tu_viet", ascending=False).head(15)[
    ["nhom_lop", "so_ngay", "video_xem_het", "tin_tu_viet", "tin_bam_nut", "tra_loi_ban_hoc_ai", "y_da_viet", "ty_le_hidden", "max_dong_video_1_ngay"]].to_string())
print("\n== Top 10 theo dòng video / 1 ngày (dò treo tab) ==")
print(P.sort_values("max_dong_video_1_ngay", ascending=False).head(10)[
    ["nhom_lop", "so_ngay", "video_mo", "video_xem_het", "dong_video", "max_dong_video_1_ngay", "ty_le_hidden", "tin_tu_viet"]].to_string())
OUT.mkdir(exist_ok=True)
P.to_csv(OUT / "chang4_axes.csv", encoding="utf-8")

# ======================================================================
# Chia nhóm (định nghĩa tính được; ngưỡng chọn sau khi xem phân bố ở trên)
#   Ghé qua : so_ngay <= 2
#   Học đều : so_ngay >= 3, chưa đạt điều kiện chủ động
#   Học chủ động (pro): so_ngay >= 3 VÀ (tin_tu_viet >= 5 HOẶC tra_loi_ban_hoc_ai >= 3 HOẶC y_da_viet >= 1)
# Trục chia: độ đều đặn (so_ngay) + mức chủ động AI + Sổ hiểu bài.
# => Chỉ số so sánh KHÔNG vòng lặp: video (không dùng để chia). AI/Sổ ở nhóm pro cao là do định nghĩa.
# ======================================================================
ORDER = ["Ghé qua", "Học đều", "Học chủ động (pro)"]
pro = (P.so_ngay >= 3) & ((P.tin_tu_viet >= 5) | (P.tra_loi_ban_hoc_ai >= 3) | (P.y_da_viet >= 1))
P["nhom"] = "Ghé qua"
P.loc[(P.so_ngay >= 3) & ~pro, "nhom"] = "Học đều"
P.loc[pro, "nhom"] = "Học chủ động (pro)"

pairs["nhom"] = pairs.ma_hv.map(P.nhom)
C["nhom"] = C.ma_hv.map(P.nhom)
nb_base = P[P.active_tu_17_11]

f1 = lambda x: f"{x:.1f}".replace(".", ",")
print("\n\n== Nhóm ==")
rows = []
for g in ORDER:
    x = P[P.nhom == g]
    k = len(x)
    pg = pairs[pairs.nhom == g]
    cg = C[C.nhom == g]
    nb = nb_base[nb_base.nhom == g]
    r = {
        "nhom": g, "so_nguoi": k, "pct_active": 100 * k / n,
        "trung_vi_so_ngay": x.so_ngay.median(),
        # Video
        "pct_co_xem_het_1_video": 100 * (x.video_xem_het >= 1).mean(),
        "tb_video_xem_het": x.video_xem_het.mean(), "trung_vi_video_xem_het": x.video_xem_het.median(),
        "ty_le_cap_xem_het": 100 * pg.xem_het.mean() if len(pg) else float("nan"), "so_cap": len(pg),
        "ty_le_hidden": 100 * x.ty_le_hidden.mean(),
        # AI
        "pct_co_tin_tu_viet": 100 * (x.tin_tu_viet >= 1).mean(), "tb_tin_tu_viet": x.tin_tu_viet.mean(),
        "pct_tin_bam_nut": 100 * cg.nut.mean() if len(cg) else float("nan"),
        "pct_co_tra_loi_ban_hoc_ai": 100 * (x.tra_loi_ban_hoc_ai >= 1).mean(),
        # Sổ hiểu bài (mẫu số: người của nhóm có hoạt động từ 17/11)
        "nb_mau_so": len(nb), "pct_mo_so": 100 * (nb.mo_so >= 1).mean() if len(nb) else float("nan"),
        "pct_viet_y": 100 * (nb.y_da_viet >= 1).mean() if len(nb) else float("nan"),
        "so_nguoi_viet_y": int((nb.y_da_viet >= 1).sum()),
    }
    rows.append(r)
    print(f"\n[{g}] {pct(k, n)} · trung vị {r['trung_vi_so_ngay']:.0f} ngày hoạt động")
    print(f"  Video: có xem hết >=1 video {pct(int((x.video_xem_het >= 1).sum()), k)} · TB {f1(r['tb_video_xem_het'])} video xem hết/người"
          f" (trung vị {r['trung_vi_video_xem_het']:.0f}) · cặp xem hết {pct(int(pg.xem_het.sum()), len(pg)) if len(pg) else '—'}"
          f" · TB tỷ lệ flush do chuyển tab {f1(r['ty_le_hidden'])}%")
    print(f"  AI: có tin tự viết {pct(int((x.tin_tu_viet >= 1).sum()), k)} · TB {f1(r['tb_tin_tu_viet'])} tin tự viết/người"
          f" · tin bấm nút {pct(int(cg.nut.sum()), len(cg)) if len(cg) else '—'} tin của nhóm"
          f" · có trả lời bạn học AI {pct(int((x.tra_loi_ban_hoc_ai >= 1).sum()), k)}")
    if len(nb):
        print(f"  Sổ (mẫu số = người của nhóm hoạt động từ 17/11): mở sổ {pct(int((nb.mo_so >= 1).sum()), len(nb))}"
              f" · viết >=1 ý {pct(int((nb.y_da_viet >= 1).sum()), len(nb))}")
pd.DataFrame(rows).round(1).to_csv(OUT / "chang4_segments.csv", index=False, encoding="utf-8")

# Ai lọt vào pro theo điều kiện nào
pp = P[pro]
print(f"\nPro lọt vì: tin_tu_viet>=5: {(pp.tin_tu_viet >= 5).sum()} · tra_loi_ban_hoc_ai>=3: {(pp.tra_loi_ban_hoc_ai >= 3).sum()}"
      f" · y_da_viet>=1: {(pp.y_da_viet >= 1).sum()} · chỉ nhờ Sổ: {((pp.y_da_viet >= 1) & (pp.tin_tu_viet < 5) & (pp.tra_loi_ban_hoc_ai < 3)).sum()}")
gq = P[(P.nhom == "Ghé qua") & (P.tin_tu_viet >= 5)]
print(f"Ghé qua nhưng >=5 tin tự viết (hỏi dồn trong 1–2 ngày): {len(gq)} người")

# ======================================================================
# Kiểm nhóm pro không lẫn tài khoản test / nội bộ / nhiễu
# ======================================================================
print("\n== Kiểm nhóm pro ==")
print("  nhom_lop:", pp.nhom_lop.value_counts().to_dict(), "· khoa:", pp.khoa.fillna("(trống)").value_counts().to_dict())
cre = L.set_index("ma_hv").ngay_tao_tai_khoan.reindex(pp.index)
print("  ngày tạo tài khoản:", cre.value_counts().to_dict())
cp = C[C.ma_hv.isin(pp.index) & C.tu_viet].copy()
txt = cp.cau_hoc_vien_viet.fillna("").str.lower().str.strip()
cp["test_like"] = txt.str.fullmatch(r"(test|testing|thử|thu|abc|asd\w*|123\w*|\.+|a+|hi|hello|alo|chào|ok|oke)[\s!.?]*")
cp["ngan"] = txt.str.split().str.len() <= 3
lab = pd.read_csv(ROOT / "work/3-labeling/labels.csv")[["ma_tin", "nhan_A"]]
cp = cp.merge(lab, on="ma_tin", how="left")
q = cp.groupby("ma_hv").agg(tin=("ma_tin", "size"), test_like=("test_like", "sum"), ngan=("ngan", "mean"),
                            nhan_mau=("nhan_A", "count"), ngoai_bai=("nhan_A", lambda s: (s == "ngoai_bai").sum()))
print(f"  tin tự viết của nhóm pro: {len(cp)} · kiểu thử hệ thống (test/hi/ok/abc…): {int(cp.test_like.sum())} tin, "
      f"ở {int((q.test_like > 0).sum())} người; người có >50% tin là test-like: {int((q.test_like / q.tin > .5).sum())}")
print(f"  người có >60% tin tự viết <=3 chữ: {int((q.ngan > .6).sum())} → {list(q[q.ngan > .6].index)}")
print(f"  trong mẫu 300 tin đã gắn nhãn: {int(q.nhan_mau.sum())} tin của pro, ngoai_bai {int(q.ngoai_bai.sum())}")
odd = pp[(pp.max_dong_video_1_ngay > 300) | (pp.ty_le_hidden > .85)]
print(f"  cờ video bất thường (>300 dòng video/1 ngày hoặc >85% flush do chuyển tab): {len(odd)} → {odd.index.tolist()}")
print("  HV0C9965 (cờ từ Chặng 2) thuộc nhóm:", P.nhom.get("HV0C9965"))
P.to_csv(OUT / "chang4_axes.csv", encoding="utf-8")
