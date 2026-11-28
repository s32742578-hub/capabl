import streamlit as st
from llm import get_decision

st.set_page_config(page_title="Hospital Decision-Support Agent", layout="wide")

st.markdown("""
<h1 style='text-align:center; color:#0E4C7A;'>🏥 Hospital Decision-Support Agent</h1>
<p style='text-align:center; color:grey;'>RAG + LLM Powered - Patient ki problem likho, Agent Hospital ke Rules se jawab dega</p>
""", unsafe_allow_html=True)
st.divider()

col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("🩺 Patient Details")
    name = st.text_input("Patient ka Naam", placeholder="Ex: Ram Kumar")
    age = st.number_input("Age", min_value=1, max_value=120, value=30)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    complaints = st.text_area("Symptoms likho", placeholder="Ex: 2 din se tez bukhar, ulti...", height=160)
    analyze = st.button("🔍 Analyze Patient", use_container_width=True, type="primary")

with col2:
    st.subheader("📋 Agent ka Decision (RAG + LLM)")
    if analyze:
        if not complaints:
            st.warning("Pehle symptoms likho ji!")
        else:
            result = get_decision(name, age, gender, complaints)
            st.markdown(f"**Patient:** {name} | Age: {age} | Gender: {gender}")
            st.markdown(f"**Triage Level:** :{result['color']}[{result['level']}]")
            st.markdown(f"**Department:** {result['dept']}")
            st.markdown(f"**Tests:** {result['test']}")
            st.markdown("**Action:**")
            st.info(result['action'])
            st.markdown("**Hospital Rules se mila (RAG):**")
            st.code(result['context'])
            st.success("✅ Decision Ready")
    else:
        st.info("👈 Left side me symptoms likho aur Analyze dabao")

st.divider()
st.caption("⚠️ Note: Ye Decision-Support Agent hai. Final decision hamesha Doctor lega. | Files: app.py + llm.py + prompts.py + rag.py")
