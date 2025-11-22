import streamlit as st
st.title("The Smart Grocery Calculator")

st.subheader("Items Available and its price per kg/litre")

st.write("1.Rice - 60Rs per kg")
st.write("2.Sugar - 45Rs per kg")
st.write("3.Oil - 120Rs per litre")

rice_qty= st.number_input("Enter quantity of Rice(kg):")
sugar_qty=st.number_input("Enter quantity of Sugar(kg):")
oil_qty=st.number_input("Enter the quantity of Oil(kg):")

total_before=rice_qty*60+sugar_qty*45+oil_qty*120

if total_before>500:
 discount=total_before*0.10
else:
 dicount=0

final_amt= total_before-discount

st.subheader("Bill Summary")
st.write(f"Total Price Before Discount: Rs  {total_before}")
st.write(f"Discount Applied: Rs {discount}")
st.write(f"Total amount to pay : Rs {final_amt}")
