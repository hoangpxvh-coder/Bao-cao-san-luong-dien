import streamlit as st
import pandas as pd

# Cấu hình trang rộng rãi
st.set_page_config(page_title="Báo cáo Sản lượng Điện", layout="wide")
st.title("📊 Báo cáo Sản lượng Điện Tự động")

# 1. Đọc và chuẩn hóa dữ liệu từ file Excel
df = pd.read_excel("Data.generator.xlsx")
df["Ngày"] = pd.to_datetime(df["Ngày"]).dt.date  # Chuyển cột Ngày về định dạng ngày chuẩn (bỏ giờ 00:00:00)

# 2. Tạo bộ lọc "Từ ngày - Đến ngày" cho người quản lý
st.subheader("1. Chọn khoảng thời gian xem báo cáo")
ngay_nho_nhat = df["Ngày"].min()
ngay_lon_nhat = df["Ngày"].max()

col_ngay1, col_ngay2 = st.columns(2)
with col_ngay1:
    tu_ngay = st.date_input("Từ ngày:", value=ngay_nho_nhat, min_value=ngay_nho_nhat, max_value=ngay_lon_nhat)
with col_ngay2:
    den_ngay = st.date_input("Đến ngày:", value=ngay_lon_nhat, min_value=ngay_nho_nhat, max_value=ngay_lon_nhat)

# 3. Lọc dữ liệu theo ngày đã chọn và tính Tổng tự động
df_loc = df[(df["Ngày"] >= tu_ngay) & (df["Ngày"] <= den_ngay)]

tong_dau_cuc = df_loc["Đầu cực (kWh)"].sum()
tong_phap_tuyen = df_loc["Pháp tuyến (kWh)"].sum()

# 4. Hiển thị con số Tổng sản lượng nổi bật
st.subheader(f"2. Tổng sản lượng từ {tu_ngay.strftime('%d/%m/%Y')} đến {den_ngay.strftime('%d/%m/%Y')}")
col1, col2, col3 = st.columns(3)
col1.metric("Tổng sản lượng Đầu cực (kWh)", f"{tong_dau_cuc:,.2f}")
col2.metric("Tổng sản lượng Pháp tuyến (kWh)", f"{tong_phap_tuyen:,.2f}")
col3.metric("Số ngày thống kê", f"{len(df_loc)} ngày")

# 5. Vẽ biểu đồ cột so sánh theo từng ngày
st.subheader("3. Biểu đồ diễn biến sản lượng theo ngày")
bieu_do_df = df_loc.set_index("Ngày")[["Đầu cực (kWh)", "Pháp tuyến (kWh)"]]
st.bar_chart(bieu_do_df)

# 6. Hiển thị bảng dữ liệu chi tiết bên dưới
with st.expander("Xem chi tiết bảng số liệu đã lọc"):
    st.dataframe(df_loc, use_container_width=True, hide_index=True)