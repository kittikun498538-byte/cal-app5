import streamlit as st
import math

# ฟังก์ชันหลักสำหรับรันแอป
def main():
    st.set_page_config(page_title="ระบบคำนวณค่าบริการ", layout="wide")
    
    st.title("คิดค่าบริการงานติดตั้งอุปกรณ์ ธุรกิจเสริม")
    st.divider()

    # --- 1. ส่วนของค่าแรงพนักงาน ---
    st.header("ค่าแรงพนักงาน")
    # ข้อมูลอัตราค่าแรงต่อชั่วโมง
    staff_data = [
        {"level": "พชง.3", "rate": 87.77},
        {"level": "พชง.4", "rate": 103.48},
        {"level": "พชง.5", "rate": 125.30},
        {"level": "พชง.6", "rate": 164.19},
    ]
    
    total_wage = 0
    cols_h = st.columns([2, 2, 2, 2, 2])
    cols_h[0].write("**ระดับ**")
    cols_h[1].write("**ราคา/ชม**")
    cols_h[2].write("**ชั่วโมง**")
    cols_h[3].write("**จำนวนคน**")
    cols_h[4].write("**รวม**")

    for s in staff_data:
        c1, c2, c3, c4, c5 = st.columns([2, 2, 2, 2, 2])
        c1.text(s["level"])
        c2.text(f"{s['rate']:.2f}")
        hr = c3.number_input("ชม.", value=1, key=f"h_{s['level']}", label_visibility="collapsed")
        qty = c4.number_input("คน", value=0, key=f"q_{s['level']}", label_visibility="collapsed")
        
        row_wage = s['rate'] * hr * qty
        total_wage += row_wage
        c5.text(f"{row_wage:,.2f}")

    st.divider()

    # --- 2. ส่วนของค่าปลดสับ ---
    st.header("ค่าปลดสับ")
    cs1, cs2, cs3 = st.columns([4, 4, 2])
    s_rate = cs1.number_input("ราคาต่อครั้ง", value=570.0)
    s_qty = cs2.number_input("จำนวนครั้ง", value=0)
    total_switch = s_rate * s_qty
    cs3.metric("รวมค่าปลดสับ", f"{total_switch:,.2f}")
    
    st.divider()

    # --- 3. ส่วนรายการอุปกรณ์ ---
    st.header("รายการอุปกรณ์")
    items = [
        {"name": "Bird Spikes", "price": 325.0, "qty": 3},
        {"name": "LIGHTNING ARRESTER COVERS", "price": 110.0, "qty": 3},
        {"name": "DROPOUT FUSE CUTOUT COVERS", "price": 670.0, "qty": 3},
        {"name": "TRANSFORMER BUSHING COVERS", "price": 294.0, "qty": 3},
    ]
    
    total_items = 0
    ih = st.columns([4, 2, 2, 2])
    ih[0].write("**รายการ**")
    ih[1].write("**ราคา/หน่วย**")
    ih[2].write("**จำนวน**")
    ih[3].write("**รวม**")

    for i, item in enumerate(items):
        ic1, ic2, ic3, ic4 = st.columns([4, 2, 2, 2])
        ic1.text_input("ชื่อรายการ", item["name"], key=f"n_{i}", label_visibility="collapsed")
        p = ic2.number_input("ราคาหน่วย", item["price"], key=f"p_{i}", label_visibility="collapsed")
        q = ic3.number_input("จำนวนชิ้น", item["qty"], key=f"qty_{i}", label_visibility="collapsed")
        
        row_p = p * q
        total_items += row_p
        ic4.text(f"{row_p:,.2f}")

    st.divider()

    # --- 4. ส่วนสรุปงบประมาณ ---
    # รวมราคาต้นทุนทั้งหมด
    raw_total = total_wage + total_switch + total_items
    
    # สูตรปัดเศษขึ้นให้เป็นหลักร้อยเต็ม (เช่น 5,288.22 -> 5,300)
    final_billed = math.ceil(raw_total / 100) * 100 if raw_total > 0 else 0
    
    st.subheader("📊 สรุปงบประมาณ")
    st.write(f"ราคารวมคำนวณจริง: {raw_total:,.2f} บาท")
    
    # แสดงราคาสุทธิที่ปัดเศษแล้ว โดยไม่มีคำว่า (ปัดเศษหลักร้อย)
    st.info(f"### ราคาที่เสนอผู้ใช้ไฟ: {final_billed:,.0f} บาท")

# สั่งให้ฟังก์ชันหลักทำงาน
if __name__ == "__main__":
    main()