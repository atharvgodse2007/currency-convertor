
import streamlit as st
import requests

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Currency Converter",
    page_icon="💱",
    layout="centered"
)

# SESSION STATE
if "history" not in st.session_state:
    st.session_state.history = []

if "from_currency" not in st.session_state:
    st.session_state.from_currency = "USD"

if "to_currency" not in st.session_state:
    st.session_state.to_currency = "INR"

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10152b, #202b50);
    color: white;
}

h1 {
    color: white;
    text-align: center;
}

div.stButton > button {
    background-color: #7657e8;
    color: white;
    border-radius: 12px;
    border: none;
    font-weight: bold;
    min-height: 42px;
}

div.stButton > button:hover {
    background-color: #967df5;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# HEADER
st.title("💱 Currency Converter")
st.markdown(
    "<p style='text-align:center;color:#b8c5e0;'>"
    "Convert currencies around the world"
    "</p>",
    unsafe_allow_html=True
)

st.divider()

# CURRENCY LIST
currencies = [
    "USD", "INR", "EUR", "GBP", "JPY",
    "AUD", "CAD", "CHF", "CNY", "SGD",
    "AED", "SAR", "NZD", "KRW", "THB",
    "MYR", "IDR", "PHP", "BDT", "PKR",
    "NPR", "LKR", "ZAR", "BRL", "MXN",
    "TRY", "RUB", "HKD", "SEK", "DKK",
    "NOK", "PLN", "EGP", "QAR", "KWD"
]

# SWAP CURRENCIES
if st.button("🔄 Swap Currencies"):

    old_from = st.session_state.from_currency

    st.session_state.from_currency = (
        st.session_state.to_currency
    )

    st.session_state.to_currency = old_from

# AMOUNT INPUT
st.subheader("Enter Amount")

amount = st.number_input(
    "Amount",
    min_value=0.0,
    value=100.0,
    step=10.0
)

# CURRENCY SELECTION
col1, col2 = st.columns(2)

with col1:
    from_currency = st.selectbox(
        "From Currency",
        currencies,
        key="from_currency"
    )

with col2:
    to_currency = st.selectbox(
        "To Currency",
        currencies,
        key="to_currency"
    )

st.divider()

# CURRENCY CONVERSION
if st.button("💱 Convert Now", use_container_width=True):

    if amount <= 0:
        st.warning("Please enter an amount greater than zero.")

    elif from_currency == to_currency:

        rate = 1.0
        converted_amount = amount

        st.success(
            f"{amount:,.2f} {from_currency} = "
            f"{converted_amount:,.2f} {to_currency}"
        )

        st.info("Exchange rate: 1 to 1")

        st.session_state.history.insert(
            0,
            {
                "From": from_currency,
                "To": to_currency,
                "Amount": amount,
                "Result": round(converted_amount, 2),
                "Rate": rate
            }
        )

    else:

        url = (
            f"https://open.er-api.com/v6/latest/"
            f"{from_currency}"
        )

        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()

            data = response.json()

            if data.get("result") != "success":
                st.error("Exchange rate service is unavailable.")

            else:
                rate = data["rates"][to_currency]
                converted_amount = amount * rate

                st.success(
                    f"{amount:,.2f} {from_currency} = "
                    f"{converted_amount:,.2f} {to_currency}"
                )

                st.info(
                    f"Exchange rate: 1 {from_currency} = "
                    f"{rate} {to_currency}"
                )

                st.session_state.history.insert(
                    0,
                    {
                        "From": from_currency,
                        "To": to_currency,
                        "Amount": amount,
                        "Result": round(converted_amount, 2),
                        "Rate": rate
                    }
                )

        except requests.RequestException:
            st.error(
                "Could not connect to the exchange rate API. "
                "Please try again."
            )

        except (KeyError, ValueError):
            st.error("Could not read exchange rate data.")

# CONVERSION HISTORY
st.divider()
st.subheader("📜 Conversion History")

if st.session_state.history:

    st.dataframe(
        st.session_state.history,
        use_container_width=True,
        hide_index=True
    )

    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.rerun()

else:
    st.info("No conversions yet. Start converting!")

# FOOTER
st.divider()

st.caption(
    "Currency Converter | Built with Python and Streamlit"
)
