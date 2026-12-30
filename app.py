import streamlit as st
import pandas as pd
from data.scheme_master import load_scheme_directory, evaluate_directory, refresh_scheme_directory
from utils.scheme_mapping import search_schemes

st.set_page_config(page_title="MFD EDGE | Scheme Master", page_icon="📊", layout="wide")
st.title("MFD EDGE")
st.caption("Mutual Fund Research Portal")
page = st.sidebar.radio("Navigation", ["Dashboard", "Scheme Master", "Eligibility Rules", "Data Status"])

@st.cache_data(ttl=21600)
def get_master():
    return evaluate_directory(load_scheme_directory())

if page == "Dashboard":
    st.info("Milestone 1: live scheme discovery and conservative eligibility screening.")
    a,b,c = st.columns(3)
    a.metric("Plan", "Regular")
    b.metric("Option", "Growth")
    c.metric("Structure", "Open-ended")
    st.write("Next modules: performance, risk, fund managers, portfolio research and recommendations.")
elif page == "Scheme Master":
    st.subheader("Automated Scheme Master")
    qcol, bcol = st.columns([4,1])
    query = qcol.text_input("Search scheme name or AMC", placeholder="e.g. HDFC Flexi Cap Fund")
    if bcol.button("Refresh data"):
        refresh_scheme_directory()
        get_master.clear()
        st.rerun()
    try:
        master = get_master()
        x,y,z = st.columns(3)
        x.metric("Discovered records", f"{len(master):,}")
        y.metric("Needs verification", f"{(master.mapping_status == 'REVIEW').sum():,}")
        z.metric("Clearly excluded", f"{(master.mapping_status == 'EXCLUDE').sum():,}")
        view = search_schemes(master, query) if query.strip() else master.head(30)
        st.dataframe(view, use_container_width=True, hide_index=True)
        st.caption("REVIEW means candidate only. No scheme is approved from name matching alone.")
    except Exception as exc:
        st.error(f"Could not load scheme directory: {exc}")
elif page == "Eligibility Rules":
    st.markdown("""
**Include:** Indian open-ended Regular Plan – Growth schemes in equity, hybrid, gold,
silver, REIT/InvIT, index, eligible FoF and other non-debt categories.

**Exclude:** debt-category schemes, Direct plans, IDCW/dividend/bonus options,
and closed-ended or interval schemes.

Hybrid and FoF schemes are not excluded merely because their portfolios hold debt.
The scheme's own category determines eligibility.
""")
    st.warning("Category and open-ended status require authoritative metadata verification.")
else:
    st.markdown("""
**Discovery source:** MFAPI scheme directory (`https://api.mfapi.in/mf`) provides scheme codes and names.

It is not a complete authoritative source for AMC, category, plan, option or open/closed status.
Those fields must be validated against AMFI/AMC scheme records before approval.
""")
