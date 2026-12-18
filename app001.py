import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Virtual queue ticket",
    page_icon="💳"
)

#กำหนดราคาบัตร
prices = {
    "Lopburi":30,
    "Saraburi":40,
    "Singburi":50
}

#แสดงหัวข้อเว็บไซต์
st.title("💳Virtual queue ticket")
st.write("บัตรคิวออนไลน์")

st.divider()

#แสดงประเภทบัตร
st.subheader("ประเภทบัตร")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Lopburi")
  st.write("30 บาท")

with col2:
  st.info("Saraburi")
  st.write("40 บาท")

with col3:
  st.info("Singburi")
  st.write("50 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทบัตร",
    ["Lopburi","Saraburi","Singburi"]
)
quantity = st.number_input(
    "จำนวนบัตร",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อบัตร: ",price,"บาท")
st.write("จำนวน: ",quantity,"ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อตั๋วเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทบัตร:",ticket)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อตั๋ว:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("Virtual queue ticket")
