import streamlit as st

st.set_page_config(page_title="Money Exchange Calculator", page_icon="💱")

st.title("💱 Money Exchange Rate Generator")

transaction_type = st.selectbox(
    "Select Transaction Type",
    ["AED to MMK", "MMK to AED"]
)

amount = st.number_input("Enter Amount", min_value=0.0)
cost_rate = st.number_input("Enter Cost Rate", min_value=0.0)
sell_rate = st.number_input("Enter Sell Rate", min_value=0.0)

if st.button("Calculate"):

    if cost_rate == 0 or sell_rate == 0:
        st.error("Rates cannot be zero.")
    else:

        if transaction_type == "AED to MMK":
            profit_aed = amount * (sell_rate - cost_rate)
            profit_mmk = profit_aed * sell_rate
            mmk_given = amount * sell_rate

            st.success(f"MMK to Give: {mmk_given:,.2f}")
            st.info(f"Profit (AED): {profit_aed:,.2f}")
            st.info(f"Profit (MMK): {profit_mmk:,.2f}")

        else:
            aed_given = amount / sell_rate
            cost_aed = amount / cost_rate
            profit_aed = cost_aed - aed_given
            profit_mmk = profit_aed * sell_rate

            st.success(f"AED to Give: {aed_given:,.2f}")
            st.info(f"Profit (AED): {profit_aed:,.2f}")
            st.info(f"Profit (MMK): {profit_mmk:,.2f}")
