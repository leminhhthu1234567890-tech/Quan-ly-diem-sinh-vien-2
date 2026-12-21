import streamlit as st
import pandas as pd

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu điểm sinh viên
data = {
    "Họ và tên": [
        "Lê Minh Thư", "Lê Thiên Thông", "Nguyễn Thị Hiệp",
        "Trần Thị Liên", "Huỳnh Ngọc Gia Huy", "Nguyễn Minh Huy",
        "Đồng Nguyễn Trà My", "Nguyễn Thị Thanh Thảo", "Đoàn Tiến Phát",
        "Trần Lý Tam"
    ],
    "Điểm chuyên cần": [8.0, 9.5, 7.5, 9.5, 8.0, 7.0, 9.0, 8.0, 8.5, 10.0],
    "Điểm giữa kì": [8.5, 7.5, 8.0, 9.0, 7.0, 6.5, 8.5, 7.5, 8.0, 9.0],
    "Điểm cuối kì": [9.0, 8.0, 7.0, 9.5, 8.0, 6.0, 8.5, 7.0, 8.5, 9.5]
}

df = pd.DataFrame(data)
df["Điểm tổng kết"] = (
    0.2 * df["Điểm chuyên cần"]
    + 0.3 * df["Điểm giữa kì"]
    + 0.5 * df["Điểm cuối kì"]
).round(2)


def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"


df["Xếp loại"] = df["Điểm tổng kết"].apply(xep_loai)

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# Thống kê tổng quan
dtb = df["Điểm tổng kết"].mean()
dmax = df["Điểm tổng kết"].max()
dmin = df["Điểm tổng kết"].min()
ten_max = df.loc[df["Điểm tổng kết"].idxmax(), "Họ và tên"]
ten_min = df.loc[df["Điểm tổng kết"].idxmin(), "Họ và tên"]
so_sv_dat = int((df["Điểm tổng kết"] >= 5).sum())

st.subheader("Thống kê kết quả")
c1, c2, c3 = st.columns(3)
c1.metric("Điểm trung bình lớp", f"{dtb:.2f}")
c2.metric("Số sinh viên đạt", f"{so_sv_dat}/{len(df)}")
c3.metric("Số sinh viên", len(df))

st.write(f"**Sinh viên có điểm cao nhất:** {ten_max} – {dmax:.2f}")
st.write(f"**Sinh viên có điểm thấp nhất:** {ten_min} – {dmin:.2f}")

st.subheader("Biểu đồ điểm tổng kết")
chart_data = df.set_index("Họ và tên")[["Điểm tổng kết"]]
st.bar_chart(chart_data, horizontal=True)
