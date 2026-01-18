import streamlit as st
from sim import run_simulations

st.title("Basketball Free Throw Simulation")

st.subheader("Simulation Settings")
p1_ft = st.number_input("Player 1 FT% (decimal)", 0.0, 1.0, 0.30, 0.01)
p2_ft = st.number_input("Player 2 FT% (decimal)", 0.0, 1.0, 0.39, 0.01)
n_shots = st.number_input("Free throws each (1–100)", 1, 100, 40)
n_sims = st.number_input("Simulations (1–1000)", 1, 1000, 150)

if st.button("Run Simulation"):
    summary_df, details_df = run_simulations(
        p1_ft, p2_ft, int(n_shots), int(n_sims)
    )

    st.subheader("Simulation Results")
    st.dataframe(summary_df, use_container_width=True)

    st.subheader("Simulation Details")
    st.dataframe(details_df, use_container_width=True)
