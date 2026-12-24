import streamlit as st
import matplotlib.pyplot as plt

# 1. Dữ liệu
import pandas as pd

data = {
    "Ho_ten": ["Nguyễn Văn An", "Trần Thị Bình", "Lê Thị Chi", "Phạm Tiến Dũng", "Hoàng Thu Hà", "Vũ Ngọc Lan", "Đặng Quang Minh", "Bùi Hoài Nam", "Đỗ Hồng Phúc", "Ngô Thu Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky":    [7.5, 8, 6, 9, 7, 5.5, 8.5, 6.5, 7.5, 9.5],
    "Cuoi_ky":    [8, 8, 6.5, 9, 7, 4, 8.5, 4.5, 3.5, 9]
}
df = pd.DataFrame(data)

# 2. Điểm tổng kết
df["Tong_ket"] = (0.2 * df["Chuyen_can"]
                  + 0.3 * df["Giua_ky"]
                  + 0.5 * df["Cuoi_ky"]).round(2)

# 3. Xếp loại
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

# 4. Thống kê
diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()

# 5. Giao diện
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

ten_cot = {"Ho_ten": "Họ tên", "Chuyen_can": "Chuyên cần", "Giua_ky": "Giữa kỳ",
           "Cuoi_ky": "Cuối kỳ", "Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"}
st.subheader("Bảng điểm")
st.dataframe(df.rename(columns=ten_cot), hide_index=True)

st.subheader("Thống kê")
st.write(f"Điểm trung bình của lớp: **{diem_tb:.2f}**")
st.write(f"Cao nhất: **{cao_nhat['Ho_ten']}** ({cao_nhat['Tong_ket']})")
st.write(f"Thấp nhất: **{thap_nhat['Ho_ten']}** ({thap_nhat['Tong_ket']})")
st.write(f"Số sinh viên đạt: **{so_dat}**")

st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
for cot in ["Chuyen_can", "Giua_ky", "Cuoi_ky", "Tong_ket", "Xep_loai"]:
    st.write(f"{ten_cot[cot]}: **{sv[cot]}**")

st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
fig.tight_layout()
st.pyplot(fig)

# Thông tin người tạo (SỬA LẠI CHO ĐÚNG)
st.divider()
st.caption("Người tạo: Nguyễn Nhật Tân - MSSV: 045208007090")
