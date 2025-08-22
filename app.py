import streamlit as st
import pandas as pd
import altair as alt

# Initialize session state
if "sales_data" not in st.session_state:
    st.session_state.sales_data = []

st.title("Supermarket Daily Sales Analyzer")

# --- Input Form ---
with st.form("sales_form"):
    product = st.text_input("Product Name")
    quantity = st.number_input("Quantity Sold", min_value=1, step=1)
    price = st.number_input("Price per Unit (₹)", min_value=0.0, format="%.2f")
    submitted = st.form_submit_button("Add Sale")

    if submitted and product:
        revenue = quantity * price
        st.session_state.sales_data.append({
            "Product": product,
            "Quantity": quantity,
            "Price": price,
            "Revenue": revenue
        })
        st.success(f"Added: {product} - ₹{revenue:.2f}")

# --- Display Sales Table ---
if st.session_state.sales_data:
    df = pd.DataFrame(st.session_state.sales_data)
    st.subheader("Today's Sales")
    st.dataframe(df, use_container_width=True)

    # --- Total Revenue ---
    total_revenue = df["Revenue"].sum()
    st.metric(label="Total Revenue", value=f"₹{total_revenue:.2f}")

    # --- Bar Chart ---
    chart = alt.Chart(df).mark_bar().encode(
        x=alt.X("Product", sort="-y"),
        y="Revenue",
        color="Product"
    ).properties(title="Revenue by Product")
    st.altair_chart(chart, use_container_width=True)
else:
    st.info("No sales data yet. Add entries above.")

# --- Optional: Reset Button ---
if st.button("Reset Sales Data"):
    st.session_state.sales_data = []
    st.experimental_rerun()
