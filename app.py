import streamlit as st
from main import compile_system
from benchmarks.evaluator import run_benchmarks

st.set_page_config(page_title="AI Software Compiler", layout="wide")

st.title("⚙️ Autonomous Software Compiler")

prompt = st.text_area(
    "Enter product requirements",
    value="Build a ticketing platform with analytics and payments",
    height=180,
)

if st.button("Compile System"):
    result = compile_system(prompt)

    st.subheader("Intent IR")
    st.json(result["intent_ir"])

    st.subheader("Architecture")
    st.json(result["architecture"])

    st.subheader("Generated Schema")
    st.json(result["schema"])

    st.subheader("Validation")
    st.json(result["validation"])

    st.subheader("Runtime")
    st.json(result["runtime"])

st.divider()

if st.button("Run Benchmarks"):
    data = run_benchmarks()
    st.table(data)
