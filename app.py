import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# CSS tạo điểm nhấn màu sắc đẹp, chữ không có dấu gạch ngang
st.markdown(
    """
    <style>
        .main-banner {
            background: linear-gradient(135deg, #16534B 0%, #268275 65%, #182B49 100%);
            padding: 22px 26px;
            border-radius: 14px;
            color: #FFFFFF;
            margin-bottom: 18px;
            box-shadow: 0 6px 18px rgba(24, 43, 73, 0.16);
        }
        .main-banner h1 {
            margin: 0;
            font-size: 30px;
            font-weight: 800;
            letter-spacing: 0.5px;
            color: #FFFFFF;
        }
        .main-banner p {
            margin: 6px 0 0 0;
            font-size: 14px;
            color: #E5B53B;
            font-weight: 600;
        }
        .kpi-card {
            background: #F4FAF8;
            border-left: 5px solid #268275;
            border-radius: 10px;
            padding: 12px 14px;
            margin-bottom: 8px;
        }
        .kpi-card.orange {
            background: #FFF9F0;
            border-left-color: #E69635;
        }
        .kpi-card.navy {
            background: #F2F5FA;
            border-left-color: #182B49;
        }
        .kpi-card.gold {
            background: #FFFDF2;
            border-left-color: #E5B53B;
        }
        .kpi-label {
            font-size: 12px;
            color: #4A5568;
            font-weight: 600;
        }
        .kpi-value {
            font-size: 20px;
            color: #182B49;
            font-weight: 800;
            margin-top: 2px;
        }
        .footer-note {
            text-align: center;
            font-size: 12px;
            color: #6B7280;
            margin-top: 20px;
            padding-top: 10px;
            border-top: 1px solid #E5E7EB;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="main-banner">
        <h1>QUẢN LÝ ĐIỂM SINH VIÊN</h1>
        <p>Bảng điểm, thống kê, tra cứu cá nhân và biểu đồ trực quan</p>
    </div>
    """,
    unsafe_allow_html=True,
)

data = {
    "Họ và tên": ["Anh", "Bảo", "Đạt", "Giang", "Huy", "Khánh", "Linh", "Ngọc", "Thảo", "Vy"],
    "Chuyên cần": [8.0, 9.0, 6.5, 9.5, 7.5, 6.0, 8.5, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuối kỳ": [7.8, 8.2, 6.8, 9.2, 7.2, 5.8, 8.8, 7.0, 7.4, 9.4],
}
df = pd.DataFrame(data)

df["Tong_ket"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5.0).sum()

st.subheader("2. Thống kê chung của lớp")
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Điểm TB lớp</div><div class="kpi-value">{diem_tb:.2f}</div></div>',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f'<div class="kpi-card gold"><div class="kpi-label">Cao nhất</div><div class="kpi-value">{sv_cao["Họ và tên"]} ({sv_cao["Tong_ket"]})</div></div>',
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f'<div class="kpi-card orange"><div class="kpi-label">Thấp nhất</div><div class="kpi-value">{sv_thap["Họ và tên"]} ({sv_thap["Tong_ket"]})</div></div>',
        unsafe_allow_html=True,
    )
with c4:
    st.markdown(
        f'<div class="kpi-card navy"><div class="kpi-label">Số SV đạt</div><div class="kpi-value">{so_dat}/{len(df)}</div></div>',
        unsafe_allow_html=True,
    )

st.subheader("3. Tra cứu điểm theo sinh viên")
chon_sv = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
sv = df[df["Họ và tên"] == chon_sv].iloc[0]

s1, s2, s3, s4, s5 = st.columns(5)
s1.metric("Chuyên cần", sv["Chuyên cần"])
s2.metric("Giữa kỳ", sv["Giữa kỳ"])
s3.metric("Cuối kỳ", sv["Cuối kỳ"])
s4.metric("Tong_ket", sv["Tong_ket"])
s5.metric("Xep_loai", sv["Xep_loai"])

st.subheader("4. Biểu đồ điểm tổng kết")
mau_cot = []
for loai in df["Xep_loai"]:
    if loai == "Giỏi":
        mau_cot.append("#16534B")
    elif loai == "Khá":
        mau_cot.append("#268275")
    elif loai == "Trung bình":
        mau_cot.append("#E69635")
    else:
        mau_cot.append("#C0392B")

fig, ax = plt.subplots(figsize=(9, 4.6))
bars = ax.bar(df["Họ và tên"], df["Tong_ket"], color=mau_cot, edgecolor="none", width=0.62)
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontsize=13, fontweight="bold", color="#182B49", pad=12)
ax.set_xlabel("Sinh viên", fontsize=10, fontweight="bold", color="#182B49")
ax.set_ylabel("Điểm tổng kết", fontsize=10, fontweight="bold", color="#182B49")
ax.set_ylim(0, 10.6)
ax.grid(axis="y", linestyle="--", alpha=0.45)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

for bar, val in zip(bars, df["Tong_ket"]):
    ax.text(bar.get_x() + bar.get_width() / 2, val + 0.18, f"{val:.2f}", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#182B49")

st.pyplot(fig)

st.markdown(
    '<div class="footer-note">Người tạo ứng dụng: Hoàng Nguyễn Bảo Trâm · STT 53 · MSSV [MSSV của bạn]</div>',
    unsafe_allow_html=True,
)
