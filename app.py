import streamlit as st
from data.scheme_universe import ELIGIBLE_CATEGORY_GROUPS, EXCLUDED_CATEGORIES

st.set_page_config(
    page_title="MFD EDGE | Mutual Fund Research",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .block-container {padding-top: 1.8rem; padding-bottom: 2rem;}
    .brand {font-size: 2rem; font-weight: 800; letter-spacing: .04em; color: #087f73;}
    .subbrand {font-size: 1rem; color: #64748b; margin-top: -.35rem;}
    div[data-testid="stMetric"] {background: #f7faf9; padding: 14px; border-radius: 10px; border: 1px solid #e2e8f0;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## MFD EDGE")
    st.caption("Mutual Fund Research Portal")
    page = st.radio(
        "Navigation",
        ["Research Dashboard", "Scheme Search", "Research Methodology", "Data Status"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Coverage: Open-ended schemes · Regular Plan · Growth")

if page == "Research Dashboard":
    st.markdown('<div class="brand">MFD EDGE</div>', unsafe_allow_html=True)
    st.markdown('<div class="subbrand">Mutual Fund Research Portal</div>', unsafe_allow_html=True)
    st.write("")
    st.info("Research platform foundation is ready. Scheme data and analytics engines will be connected in the next development milestones.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Scheme universe", "To be populated")
    c2.metric("Plan / option", "Regular · Growth")
    c3.metric("Debt category", "Excluded")
    st.subheader("Research modules")
    cols = st.columns(3)
    modules = [
        ("📈", "Performance analytics", "Returns, rolling returns, benchmark and category comparisons."),
        ("⚖️", "Risk analytics", "Volatility, drawdown, Sharpe, Sortino, beta and capture ratios."),
        ("👥", "Fund manager research", "Current and historical managers, tenure and scheme responsibilities."),
        ("🧺", "Portfolio analysis", "Holdings, concentration, sector allocation and portfolio changes."),
        ("🧠", "Qualitative research", "Strategy, process, future potential and investment rationale."),
        ("📝", "Recommendations", "ADD / CONTINUE / WATCH / EXIT with evidence and review notes."),
    ]
    for i, (icon, title, desc) in enumerate(modules):
        with cols[i % 3]:
            with st.container(border=True):
                st.markdown(f"### {icon} {title}")
                st.write(desc)

elif page == "Scheme Search":
    st.title("Scheme Search")
    st.write("Search will be enabled after the verified scheme master and mapping engine are connected.")
    st.text_input("Scheme name or AMC", placeholder="Example: HDFC Flexi Cap Fund")
    st.caption("Only eligible open-ended Regular Plan – Growth schemes will be searchable.")

elif page == "Research Methodology":
    st.title("Research Methodology")
    st.write("Initial qualitative research weights proposed for review:")
    weights = {
        "Future potential": 35,
        "Fund manager and team": 20,
        "Portfolio quality": 25,
        "Historical performance": 10,
        "Market conditions": 10,
    }
    for label, weight in weights.items():
        st.write(f"**{label} — {weight}%**")
        st.progress(weight)
    st.warning("These weights are a research framework, not an automatic recommendation rule. Final recommendations require analyst review and supporting evidence.")
    st.subheader("Recommendation labels")
    st.markdown("""
    - **ADD:** Positive forward-looking assessment; suitable for additional allocation consideration.
    - **CONTINUE:** Existing investment thesis remains intact.
    - **WATCH:** Monitor identified concerns or changes.
    - **EXIT:** Investment thesis materially weakened or no longer suitable.
    """)

elif page == "Data Status":
    st.title("Data Status")
    st.warning("No live data sources are connected yet.")
    st.markdown("""
    Planned data layers:
    - AMFI / verified NAV source for historical NAVs.
    - Scheme master with plan, option, category and open/closed status.
    - AMC factsheets and portfolio disclosures.
    - Benchmark total-return data where available.
    - Fund manager disclosures with effective dates.
    """)
    st.caption("Every displayed metric will carry a data date, source and calculation period.")
