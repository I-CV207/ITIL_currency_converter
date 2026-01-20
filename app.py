import streamlit as st

st.set_page_config(page_title="Convertidor de Moneda ITIL-Peso", layout="centered")

st.title("💱 Convertidor moneda (ITIL a Peso)")

# Base unit approach:
# We'll use "Peso" as the base unit.
# Each entry is: unit -> factor to convert TO Peso
TO_PESO = {
    "Peso": 1.0,
    "ITIL": 9200.0,  # 1 ITIL = 9200 Pesos
}

def convert_linear(value: float, from_unit: str, to_unit: str, table: dict) -> float:
    base = value * table[from_unit]      # convert to base (Peso)
    return base / table[to_unit]         # convert base to target

st.subheader("Moneda")

col1, col2 = st.columns(2)

with col1:
    value = st.number_input("Value", value=1.0, format="%.2f")

with col2:
    from_unit = st.selectbox("From", list(TO_PESO.keys()), index=0)
    to_unit = st.selectbox("To", list(TO_PESO.keys()), index=1)

if st.button("🔄 Swap units"):
    from_unit, to_unit = to_unit, from_unit
    # Rerender selects with swapped defaults by storing state (optional)
    st.session_state["from_unit"] = from_unit
    st.session_state["to_unit"] = to_unit

try:
    result = convert_linear(value, from_unit, to_unit, TO_PESO)
    st.markdown("### Result")
    st.success(f"**{value:g}** {from_unit} = **{result:.8f}** {to_unit}")
except Exception as e:
    st.error(f"Conversion error: {e}")
