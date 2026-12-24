import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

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
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_cao['Họ và tên']} ({sv_cao['Tong_ket']})")
c3.metric("Thấp nhất", f"{sv_thap['Họ và tên']} ({sv_thap['Tong_ket']})")
c4.metric("Số SV đạt", f"{so_dat}/{len(df)}")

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
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(df["Họ và tên"], df["Tong_ket"], color="#4da6ff")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.6)
st.pyplot(fig)

st.markdown("---")
st.caption("Người tạo ứng dụng: Hoàng Nguyễn Bảo Trâm - STT: 53 - MSSV: [044308005354]")
