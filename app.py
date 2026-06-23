import streamlit as st

from src.core.orchestrator import orchestrator
from src.core.langgraph_orchestrator import langgraph_orchestrator

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="Multi-Agent Decision Assistant",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------------------------
# Session State
# --------------------------------------------------

if "session_tokens" not in st.session_state:
    st.session_state.session_tokens = 0

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("⚙️ Settings")

framework = st.sidebar.radio(
    "Orchestration Framework",
    [
        "Custom",
        "LangGraph"
    ]
)

dark_mode = st.sidebar.toggle(
    "🌙 Dark Mode",
    value=True
)

# --------------------------------------------------
# Theme
# --------------------------------------------------

if dark_mode:

    st.markdown(
        """
        <style>
        .stApp {
            background-color: #0E1117;
            color: white;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

else:

    st.markdown(
        """
        <style>
        .stApp {
            background-color: white;
            color: black;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# --------------------------------------------------
# Architecture
# --------------------------------------------------

st.sidebar.divider()

st.sidebar.title("🏗️ System Architecture")

if framework == "Custom":

    st.sidebar.write("""
Question
↓
Business Value Agent
↓
Financial Viability Agent
↓
Implementation Risk Agent
↓
Recommendation Agent
↓
Final Decision
""")

else:

    st.sidebar.write("""
START
↓
Router
↓
Business Route
↓
Market
↓
Finance
↓
Risk
↓
Recommendation
↓
END
""")

st.sidebar.divider()

st.sidebar.write("Primary Model: Phi3")

# --------------------------------------------------
# Main UI
# --------------------------------------------------

st.title("🤖 Multi-Agent Decision Assistant")

question = st.text_area(
    "Enter a business decision question",
    height=120,
    value="Should Rajiv Gandhi International Airport deploy autonomous cleaning robots?"
)

# --------------------------------------------------
# Run Analysis
# --------------------------------------------------

if st.button("Run Analysis"):

    with st.spinner("Running agents..."):

        if framework == "Custom":
            result = orchestrator(question)
        else:
            result = langgraph_orchestrator(question)

    st.success("Analysis Complete")

    query_tokens = result.get(
        "total_tokens",
        0
    )

    st.session_state.session_tokens += query_tokens

    # --------------------------------------------------
    # LangGraph Route
    # --------------------------------------------------

    if framework == "LangGraph":

        st.divider()

        st.header("🔀 Graph Execution")

        route = result.get(
            "route",
            "unknown"
        )

        st.write(
            f"Selected Route: {route}"
        )

        if route == "business":

            st.success(
                "Router → Market → Finance → Risk → Recommendation"
            )

        elif route == "general":

            st.info(
                "Router → END (Business analysis skipped)"
            )

    # --------------------------------------------------
    # Scores
    # --------------------------------------------------

    market_score = result.get(
        "market",
        {}
    ).get(
        "market_score",
        0
    )

    finance_score = result.get(
        "finance",
        {}
    ).get(
        "finance_score",
        0
    )

    risk_score = result.get(
        "risk",
        {}
    ).get(
        "risk_score",
        0
    )

    aggregated_score = round(
        (
            market_score +
            finance_score +
            risk_score
        ) / 3,
        1
    )

    st.divider()

    st.header("📊 Agent Scores")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.subheader("📈 Business Value")

        st.metric(
            "Score",
            f"{market_score}/10"
        )

        st.caption(
            "Higher score = greater business impact and adoption potential"
        )

        st.write(
            result.get(
                "market",
                {}
            ).get(
                "reason",
                "No explanation available."
            )
        )

    with col2:

        st.subheader("💰 Financial Viability")

        st.metric(
            "Score",
            f"{finance_score}/10"
        )

        st.caption(
            "Higher score = stronger ROI and cost effectiveness"
        )

        st.write(
            result.get(
                "finance",
                {}
            ).get(
                "reason",
                "No explanation available."
            )
        )

    with col3:

        st.subheader("⚠️ Implementation Risk")

        st.metric(
            "Score",
            f"{risk_score}/10"
        )

        st.caption(
            "Higher score = lower operational and implementation risk"
        )

        st.write(
            result.get(
                "risk",
                {}
            ).get(
                "reason",
                "No explanation available."
            )
        )

    # --------------------------------------------------
    # Overall Assessment
    # --------------------------------------------------

    st.divider()

    st.header("🎯 Overall Assessment")

    recommendation = result.get(
        "recommendation",
        {}
    ).get(
        "recommendation",
        "Unknown"
    )

    confidence = result.get(
        "recommendation",
        {}
    ).get(
        "confidence",
        0
    )

    reason = result.get(
        "recommendation",
        {}
    ).get(
        "reason",
        "No explanation available."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Aggregated Score",
            f"{aggregated_score}/10"
        )

    with col2:

        st.metric(
            "Confidence",
            f"{confidence}%"
        )

    st.subheader(
        f"Recommendation: {recommendation}"
    )

    st.write(reason)

    # --------------------------------------------------
    # Latency
    # --------------------------------------------------

    st.divider()

    st.header("⏱️ System Metrics")

    st.write(
        f"Business Value Agent: {result.get('market_latency', 0)} sec"
    )

    st.write(
        f"Financial Viability Agent: {result.get('finance_latency', 0)} sec"
    )

    st.write(
        f"Implementation Risk Agent: {result.get('risk_latency', 0)} sec"
    )

    st.write(
        f"Recommendation Agent: {result.get('recommendation_latency', 0)} sec"
    )

    # --------------------------------------------------
    # Tokens
    # --------------------------------------------------

    st.divider()

    st.header("🧠 Token Usage")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Tokens Used (This Query)",
            query_tokens
        )

    with col2:

        st.metric(
            "Tokens Used (This Session)",
            st.session_state.session_tokens
        )

    # --------------------------------------------------
    # Scoring Guide
    # --------------------------------------------------

    st.divider()

    st.header("📖 Scoring Guide")

    st.table(
        {
            "Score Range": [
                "9 - 10",
                "7 - 8",
                "5 - 6",
                "0 - 4"
            ],
            "Interpretation": [
                "Strongly Recommended",
                "Recommended",
                "Proceed With Caution",
                "Not Recommended"
            ]
        }
    )

    st.info(
        """
The aggregated score is calculated from:

• Business Value
• Financial Viability
• Implementation Risk

Higher scores indicate stronger suitability for implementation.
"""
    )