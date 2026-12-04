"""Chặng 4 · Bước 1: tính các trục hành vi cho từng người hoạt động.

Chạy từ thư mục gốc repo:  python tools/chang4_truc.py
Ghi tools/out/chang4_truc.csv: mỗi dòng là một người, chỉ có số đếm, không có chữ của người học.

Giữ đúng quy ước Chặng 2:
- N1: bỏ tài khoản nhom_lop = dev, labcoach-k3, (không ghi).
- N2: cửa sổ 06/10–30/11; người hoạt động = có dấu vết ở 02/04/05/07/08 trong cửa sổ.
- N3: xem hết = gộp các đoạn trùng trong cac_doan_da_xem, tổng >= 80% do_dai_giay (bỏ video thiếu độ dài).
- N4: dùng Sổ hiểu bài = viết >= 1 ý ở 07; mẫu số là người hoạt động từ 17/11.

Thêm ở Chặng 4: tin_tu_go = tin tự viết (Chặng 2) trừ tin CHÉP câu gợi ý (luật 10 của bộ nhãn A):
- trùng nguyên văn (bỏ dấu câu, chữ hoa) một câu gợi ý trên slide. Danh sách câu gợi ý lấy từ phần
  trong ngoặc của mọi câu bấm nút "giải thích giúp mình đoạn này trong bài giảng: ..." ở file 05;
- hoặc theo khuôn 'Mình chưa rõ ý "<tên mục slide>":'.
"""
from pathlib import Path
import re
import unicodedata
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
OUT = ROOT / "tools/out"
WIN = ("2026-10-06", "2026-12-01")
SO_RA_MAT = "2026-11-17"


def is_button(s: pd.Series) -> pd.Series:
    """Hai mẫu câu app tự điền khi người học bấm nút (data-dictionary)."""
    s = s.fillna("")
    return s.str.startswith("giải thích giúp mình đoạn này trong bài giảng:") | (s.str.strip() == "Vì sao mình chọn sai câu này?")


PRE = "giải thích giúp mình đoạn này trong bài giảng:"


def norm(x) -> str:
    x = unicodedata.normalize("NFC", str(x)).lower().strip()
    return re.sub(r"[\s\"“”'?.!:,]+", " ", x).strip()


def is_copy(s: pd.Series, suggestions: set) -> pd.Series:
    """Tin chép nguyên câu gợi ý trên slide (không phải câu bấm nút)."""
    s = s.fillna("")
    n = s.map(norm)
    return (n.isin(suggestions) | n.str.replace(r" c$", "", regex=True).isin(suggestions)
            | s.str.match(r'^Mình chưa rõ ý ".*":\s*$'))


def load(name: str, tcol: str = "thoi_diem_vn") -> pd.DataFrame:
    df = pd.read_csv(D / f"{name}.csv")
    df = df[~df.ma_hv.isin(BAD)].copy()
    df["t"] = pd.to_datetime(df[tcol])
    return df[(df.t >= WIN[0]) & (df.t < WIN[1])]


def covered_seconds(cells: pd.Series) -> float:
    """Gộp mọi đoạn 'a-b' của một cặp người × video, đoạn trùng chỉ tính một lần."""
    segs = []
    for cell in cells.dropna():
        for part in str(cell).split(";"):
            if "-" in part:
                a, b = part.split("-", 1)
                try:
                    a, b = float(a), float(b)
                except ValueError:
                    continue
                if b > a:
                    segs.append((a, b))
    segs.sort()
    total, cur_a, cur_b = 0.0, None, None
    for a, b in segs:
        if cur_b is None or a > cur_b:
            if cur_b is not None:
                total += cur_b - cur_a
            cur_a, cur_b = a, b
        else:
            cur_b = max(cur_b, b)
    if cur_b is not None:
        total += cur_b - cur_a
    return total


L = pd.read_csv(D / "01_learners.csv")
BAD = set(L[L.nhom_lop.isin(["dev", "labcoach-k3", "(không ghi)"])].ma_hv)

S02 = load("02_app_sessions")
V = load("04_video_events")
C = load("05_tutor_chat")
A06 = load("06_ai_classmate_messages")
N7 = load("07_notebook_entries", "tao_luc_vn")
N8 = load("08_notebook_events")

# --- người hoạt động và số ngày hoạt động (02/04/05/07/08, như Chặng 2)
trace = pd.concat([d[["ma_hv", "t"]] for d in (S02, V, C, N7, N8)])
trace["ngay"] = trace.t.dt.date
U = trace.groupby("ma_hv").agg(so_ngay=("ngay", "nunique"), ngay_dau=("t", "min"), ngay_cuoi=("t", "max"))
U["so_tuan"] = trace.assign(w=trace.t.dt.isocalendar().week).groupby("ma_hv").w.nunique()
U["hoat_dong_tu_17_11"] = trace[trace.t >= SO_RA_MAT].groupby("ma_hv").size().reindex(U.index).notna()

# --- video
vid = pd.read_csv(D / "03_videos.csv").set_index("video").do_dai_giay
pairs = V.groupby(["ma_hv", "video"]).cac_doan_da_xem.apply(covered_seconds).rename("giay").reset_index()
pairs["do_dai"] = pairs.video.map(vid)
pairs = pairs[pairs.do_dai.notna() & (pairs.do_dai > 0)]
pairs["xem_het"] = pairs.giay >= 0.8 * pairs.do_dai
U["video_mo"] = pairs.groupby("ma_hv").size()
U["video_xem_het"] = pairs.groupby("ma_hv").xem_het.sum()
fl = V[V.su_kien == "video_segments_flushed"]
U["flush"] = fl.groupby("ma_hv").size()
U["flush_hidden"] = fl[fl.ly_do_ghi == "hidden"].groupby("ma_hv").size()
U["tua_qua_cau_hoi"] = V[V.tua_qua_cau_hoi == 1].groupby("ma_hv").size()

# --- trợ giảng AI
_raw = pd.read_csv(D / "05_tutor_chat.csv").cau_hoc_vien_viet.fillna("")
SUGG = set(_raw[_raw.str.startswith(PRE)].str[len(PRE):].map(norm))
C["nut"] = is_button(C.cau_hoc_vien_viet)
C["chep"] = ~C.nut & is_copy(C.cau_hoc_vien_viet, SUGG)
tv = C[~C.nut]
tg = tv[~tv.chep]
U["tin_tong"] = C.groupby("ma_hv").size()
U["tin_nut"] = C[C.nut].groupby("ma_hv").size()
U["tin_tu_viet"] = tv.groupby("ma_hv").size()
U["tra_loi_ban_hoc_ai"] = tv[tv.kieu == "reply"].groupby("ma_hv").size()
U["goi_ten_ban_hoc_ai"] = tv[tv.kieu == "mention"].groupby("ma_hv").size()
U["ngay_co_tin_tu_viet"] = tv.assign(n=tv.t.dt.date).groupby("ma_hv").n.nunique()
U["tin_chep_goi_y"] = tv[tv.chep].groupby("ma_hv").size()
U["tin_tu_go"] = tg.groupby("ma_hv").size()
U["ngay_co_tin_tu_go"] = tg.assign(n=tg.t.dt.date).groupby("ma_hv").n.nunique()
U["tra_loi_ban_hoc_ai_tu_go"] = tg[tg.kieu == "reply"].groupby("ma_hv").size()
U["loi_ban_hoc_ai_hien"] = A06.groupby("ma_hv").size()

# --- Sổ hiểu bài
U["so_mo"] = N8[N8.su_kien == "so_hieu_bai_opened"].groupby("ma_hv").size()
U["y_da_viet"] = N7.groupby("ma_hv").size()
U["lan_nho_nhan_xet"] = N7.groupby("ma_hv").so_lan_nho_nhan_xet.sum()
U["nghe_lai"] = N8[N8.su_kien == "so_hieu_bai_nghe_lai"].groupby("ma_hv").size()

num = [c for c in U.columns if c not in ("ngay_dau", "ngay_cuoi", "hoat_dong_tu_17_11")]
U[num] = U[num].fillna(0).astype(int)
U = U.join(L.set_index("ma_hv")[["nhom_lop", "khoa", "ngay_tao_tai_khoan"]])
U = U.drop(columns=["ngay_dau", "ngay_cuoi"])

OUT.mkdir(exist_ok=True)
U.to_csv(OUT / "chang4_truc.csv", encoding="utf-8-sig")
PAIRS = pairs  # để script khác import nếu cần

if __name__ == "__main__":
    print(f"Người hoạt động: {len(U)} · từ 17/11: {U.hoat_dong_tu_17_11.sum()}")
    print(f"Cặp người × video hợp lệ: {len(pairs)} · xem hết: {pairs.xem_het.sum()} ({pairs.xem_het.mean():.2%})")
    print(f"Câu gợi ý trên slide: {len(SUGG)} · tin tự viết {(~C.nut).sum()}, trong đó chép gợi ý {C.chep.sum()}")
    print(f"Có tin tự viết: {(U.tin_tu_viet > 0).sum()} · có tin bất kỳ: {(U.tin_tong > 0).sum()} · viết Sổ: {(U.y_da_viet > 0).sum()}")
    print("\nPhân vị các trục:")
    q = U[["so_ngay", "so_tuan", "video_xem_het", "tin_tu_viet", "tin_tu_go", "tra_loi_ban_hoc_ai", "y_da_viet"]]
    print(q.quantile([0.25, 0.5, 0.75, 0.9, 0.95]).T)
