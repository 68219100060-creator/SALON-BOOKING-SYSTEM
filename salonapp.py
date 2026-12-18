#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า salonapp แต่จะต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="SALON BOOKING SYSTEM",
    page_icon="✂️"
)

#กำหนดราคาบริการ
prices = {
    "ตัดผม": 250,
    "ทำสีผม": 1200,
    "ตัดผมและทำสีผม": 1350
}

#แสดงหัวข้อเว็บไซต์
st.title("✂️ SALON BOOKING SYSTEM")
st.write("ระบบจองคิวร้านตัดผมและทำสีผมออนไลน์")

st.divider()

#แสดงประเภทบริการ
st.subheader("ประเภทบริการ")
col1, col2, col3 = st.columns(3)
with col1:
    st.info("ตัดผม")
    st.write("250 บาท")

with col2:
    st.info("ทำสีผม")
    st.write("1,200 บาท")

with col3:
    st.info("ตัดผมและทำสีผม")
    st.write("1,350 บาท")

st.divider()

#แบบฟอร์มจองคิว
st.subheader("แบบฟอร์มจองคิว")
name = st.text_input("ชื่อผู้จอง")
service = st.selectbox(
    "เลือกประเภทบริการ",
    ["ตัดผม", "ทำสีผม", "ตัดผมและทำสีผม"]
)
quantity = st.number_input(
    "จำนวนคิว (ท่าน)",
    min_value=1,
    max_value=10,
    value=1
)

#คำนวณราคาบริการ
price = prices[service]
total = price * quantity

st.write("ราคาต่อคิว: ", price, "บาท")
st.write("จำนวน: ", quantity, "ท่าน")
st.subheader(f"ยอดรวม {total:,} บาท")
st.divider()

#การยืนยันการจองคิว
if st.button("ยืนยันการจองคิว"):
    if name == "":
        st.error("กรุณากรอกชื่อผู้จอง")
    else:
        st.success("จองคิวเรียบร้อยแล้ว!")

        st.subheader("สรุปการจองคิว")

        st.write("ชื่อผู้จอง:", name)
        st.write("ประเภทบริการ:", service)
        st.write("จำนวน:", quantity, "ท่าน")
        st.write("ราคาต่อคิว:", price, "บาท")

        st.success(f"ยอดชำระ {total:,} บาท")
        st.caption("SALON BOOKING SYSTEM")
