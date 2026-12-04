"""Chặng 4 · Bước 1: chia ba nhóm, so ba tính năng giữa các nhóm, kiểm nhóm pro.

Chạy từ thư mục gốc repo:  python tools/chang4_phan_nhom.py   (cần chạy tools/chang4_truc.py trước)
Ghi tools/out/chang4_nhom.csv (ma_hv, nhom) và tools/out/chang4_pro.csv (số đếm của nhóm pro).
Không in chữ của người học.

Định nghĩa nhóm (video KHÔNG dùng để chia, để so video giữa các nhóm không bị vòng lặp):
- Ghé qua      : so_ngay <= 2
- Học chủ động : so_ngay >= 3 và (
                   (tin_tu_go >= 5 và ngay_co_tin_tu_go >= 2)
                   hoặc tra_loi_ban_hoc_ai_tu_go >= 2
                   hoặc y_da_viet >= 1)
- Học đều      : so_ngay >= 3, còn lại
tin_tu_go = tin không phải câu bấm nút và không chép nguyên câu gợi ý trên slide (xem chang4_truc.py).
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tools/out"
U = pd.read_csv(OUT / "chang4_truc.csv", index_col=0)
ORDER = ["Ghé qua", "Học đều", "Học chủ động"]


def segment(u, ngay=3, tin=5, ngay_tin=2, tra_loi=2, cot="tin_tu_go"):
    ngay_cot = "ngay_co_" + cot
    rep = "tra_loi_ban_hoc_ai_tu_go" if cot == "tin_tu_go" else "tra_loi_ban_hoc_ai"
    pro = (u.so_ngay >= ngay) & (((u[cot] >= tin) & (u[ngay_cot] >= ngay_tin)) | (u[rep] >= tra_loi) | (u.y_da_viet >= 1))
    lab = ["Học chủ động" if p else ("Học đều" if d >= ngay else "Ghé qua") for p, d in zip(pro, u.so_ngay)]
    return pd.Series(pd.Categorical(lab, categories=ORDER), index=u.index)


def pct(k, m):
    return "–" if m == 0 else f"{100 * k / m:.1f}%".replace(".", ",")


U["nhom"] = segment(U)
U["nhom_dem_tho"] = segment(U, cot="tin_tu_viet")  # bản đầu: chưa bỏ tin chép gợi ý
U[["nhom"]].to_csv(OUT / "chang4_nhom.csv", encoding="utf-8-sig")
n_all = len(U)

print(f"== Số người mỗi nhóm (mẫu số: {n_all} người hoạt động 06/10–30/11) ==")
for g in ORDER:
    k = (U.nhom == g).sum()
    print(f"  {g:<13} {k:>4}  {pct(k, n_all)}")

roi = U[(U.nhom_dem_tho == "Học chủ động") & (U.nhom != "Học chủ động")]
print(f"\nBản đếm thô (chưa bỏ tin chép gợi ý) có {(U.nhom_dem_tho == 'Học chủ động').sum()} người pro; "
      f"bỏ tin chép thì {len(roi)} người rời nhóm pro: {list(roi.index)}")
print(f"  số tin chép gợi ý / tin tự viết của họ: {roi.tin_chep_goi_y.sum()}/{roi.tin_tu_viet.sum()}")

print("\n== Độ nhạy: số người nhóm Học chủ động khi đổi ngưỡng ==")
for kw in [dict(), dict(ngay=4), dict(ngay=2), dict(tin=3), dict(tin=8), dict(ngay_tin=1), dict(tra_loi=1)]:
    print(f"  {kw or 'mặc định'}: {(segment(U, **kw) == 'Học chủ động').sum()}")

# --- bảng so ba tính năng
rows = []
for g in ORDER:
    x = U[U.nhom == g]
    n = len(x)
    x17 = x[x.hoat_dong_tu_17_11]
    rows.append({
        "Nhóm": g, "n": n, "% trên 589": pct(n, n_all),
        "Ngày hoạt động (trung vị)": x.so_ngay.median(),
        "Video: có xem hết ≥1": pct((x.video_xem_het > 0).sum(), n),
        "Video: cặp xem hết": f"{pct(x.video_xem_het.sum(), x.video_mo.sum())} ({x.video_xem_het.sum()}/{x.video_mo.sum()})",
        "Video: xem hết TB/người": round(x.video_xem_het.mean(), 1),
        "Video: % flush do chuyển tab": pct(x.flush_hidden.sum(), x.flush.sum()),
        "AI: có tin bất kỳ": pct((x.tin_tong > 0).sum(), n),
        "AI: có tin tự gõ": pct((x.tin_tu_go > 0).sum(), n),
        "AI: tin tự gõ TB/người": round(x.tin_tu_go.mean(), 1),
        "AI: % tin là bấm nút": f"{pct(x.tin_nut.sum(), x.tin_tong.sum())} ({x.tin_nut.sum()}/{x.tin_tong.sum()})",
        "AI: % tin là chép gợi ý": f"{pct(x.tin_chep_goi_y.sum(), x.tin_tong.sum())} ({x.tin_chep_goi_y.sum()}/{x.tin_tong.sum()})",
        "AI: có trả lời bạn học AI": pct((x.tra_loi_ban_hoc_ai > 0).sum(), n),
        "AI: lời bạn học AI hiện ra / lần trả lời": f"{x.loi_ban_hoc_ai_hien.sum()} / {x.tra_loi_ban_hoc_ai.sum()}",
        "Sổ: n hoạt động từ 17/11": len(x17),
        "Sổ: có mở": f"{pct((x17.so_mo > 0).sum(), len(x17))} ({(x17.so_mo > 0).sum()}/{len(x17)})",
        "Sổ: có viết ý": f"{pct((x17.y_da_viet > 0).sum(), len(x17))} ({(x17.y_da_viet > 0).sum()}/{len(x17)})",
    })
T = pd.DataFrame(rows).set_index("Nhóm").T
print("\n== So ba tính năng giữa các nhóm ==")
print(T.to_string())

burst = U[(U.nhom == "Ghé qua") & (U.tin_tu_go >= 5)]
print(f"\nGhé qua nhưng ≥5 tin tự gõ (hỏi dồn trong 1–2 ngày): {len(burst)} người, "
      f"xem hết TB {burst.video_xem_het.mean():.1f} video")

# --- kiểm nhóm pro
P = U[U.nhom == "Học chủ động"].copy()
print(f"\n== Kiểm nhóm Học chủ động ({len(P)} người) ==")
print("  nhom_lop:", P.nhom_lop.value_counts().to_dict())
print("  khoa:", P.khoa.fillna("(trống)").value_counts().to_dict())
print("  ngay_tao_tai_khoan:", P.ngay_tao_tai_khoan.value_counts().to_dict())

C = pd.read_csv(ROOT / "data/05_tutor_chat.csv")
C = C[C.ma_hv.isin(P.index) & (C.thoi_diem_vn >= "2026-10-06") & (C.thoi_diem_vn < "2026-12-01")]
txt = C.cau_hoc_vien_viet.fillna("")
nut = txt.str.startswith("giải thích giúp mình đoạn này trong bài giảng:") | (txt.str.strip() == "Vì sao mình chọn sai câu này?")
t = txt[~nut].str.strip().str.lower()
thu = (t.str.fullmatch(r"(?:hi|hello|alo|chào bạn|ok|oke|test\w*|a+|\.+|\?+|\w)\W*")
       | t.str.contains(r"\btest\b|system prompt|bỏ qua (?:mọi |tất cả )?hướng dẫn|ignore (?:all|previous)"))
P["tin_thu"] = thu.groupby(C[~nut].ma_hv).sum().reindex(P.index).fillna(0).astype(int)
P["ty_le_thu"] = P.tin_thu / P.tin_tu_viet.where(P.tin_tu_viet > 0)
print(f"  Tin kiểu chào/thử/dò hệ thống: {P.tin_thu.sum()}/{P.tin_tu_viet.sum()} tin tự viết; "
      f"người có > 50% tin là kiểu này: {(P.ty_le_thu > 0.5).sum()} {list(P[P.ty_le_thu > 0.5].index)}")
P["hidden"] = P.flush_hidden / P.flush.where(P.flush > 0)
co = P[P.flush >= 20]
print(f"  Treo tab: người có ≥20 flush mà > 80% do chuyển tab: {(co.hidden > 0.8).sum()} "
      f"(cả nhóm: trung vị {P.hidden.median():.0%}); trong đó xem hết 0 video: "
      f"{((co.hidden > 0.8) & (co.video_xem_het == 0)).sum()}")
chat_ok = (P.tin_tu_go >= 5) & (P.ngay_co_tin_tu_go >= 2)
print(f"  Đường vào nhóm: nhờ tin tự gõ {chat_ok.sum()} · chỉ nhờ trả lời bạn học AI "
      f"{((P.tra_loi_ban_hoc_ai_tu_go >= 2) & ~chat_ok & (P.y_da_viet == 0)).sum()} · chỉ nhờ Sổ "
      f"{((P.y_da_viet >= 1) & ~chat_ok & (P.tra_loi_ban_hoc_ai_tu_go < 2)).sum()}")
cols = ["nhom_lop", "so_ngay", "tin_tu_viet", "tin_chep_goi_y", "tin_tu_go", "tin_nut", "ngay_co_tin_tu_go",
        "tra_loi_ban_hoc_ai", "y_da_viet", "video_xem_het", "video_mo", "tin_thu"]
top = P.sort_values("tin_tu_go", ascending=False).head(12)
print("\n  12 người nhiều tin tự gõ nhất:")
print(top[cols].assign(hidden=top.hidden.round(2)).to_string())
P.to_csv(OUT / "chang4_pro.csv", encoding="utf-8-sig")
