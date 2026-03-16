import streamlit as st
from streamlit import st_autorefresh
from dotenv import load_dotenv
load_dotenv()

from defi_researcher import AptosDefiResearcher
from analyzer import DefiAnalyzer
from recommender import AIRecommender
from onchain_researcher import AptosOnchainResearcher
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import Dict, Optional
import datetime

st.set_page_config(page_title="Aptos DeFi AI Agent", page_icon="🚀", layout="wide")

st.title("🚀 Aptos DeFi AI Agent")
st.markdown("A professional interactive dashboard for Aptos DeFi research, scoring, and AI-powered recommendations.")

# Sidebar controls
with st.sidebar:
    st.header("⚙️ Settings")
    top_n = st.slider("Top projects to analyze", min_value=3, max_value=20, value=5, step=1)
    auto_refresh = st.slider("Auto-refresh interval (seconds)", min_value=0, max_value=120, value=0, step=5,
                             help="Set to 0 to disable auto-refresh.")
    show_raw = st.checkbox("Show raw data table", value=False)
    show_onchain = st.checkbox("Show on-chain sampling", value=True)
    refresh = st.button("🔄 Refresh data")

    st.markdown("---")
    st.markdown("### 🧩 About")
    st.markdown("Aptos DeFi AI Agent integrates DefiLlama data, on-chain metrics, and OpenAI to produce data-driven insights.")
    st.markdown("Use the button below to trigger fresh research and get an AI recommendation.")

# Caching helpers
@st.cache_data(ttl=300, show_spinner=False)
def fetch_protocols() -> pd.DataFrame:
    researcher = AptosDefiResearcher()
    protocols = researcher.fetch_aptos_protocols()
    return researcher.get_metrics(protocols)

@st.cache_data(ttl=300, show_spinner=False)
def get_onchain_snapshot() -> Dict:
    onchain = AptosOnchainResearcher()
    return onchain.get_top_protocols_onchain()

@st.cache_data(ttl=300, show_spinner=False)
def get_recommendation(report: str, top_str: str) -> Dict:
    recommender = AIRecommender()
    return recommender.recommend_best_project(report, top_str)

# Main content
if refresh:
    st.cache_data.clear()

if auto_refresh > 0:
    st_autorefresh(interval=auto_refresh * 1000, key="auto_refresh")

with st.spinner("Fetching latest Aptos DeFi data..."):
    df = fetch_protocols()

if df.empty:
    st.error("No data available. Check your network or API key configuration.")
    st.stop()

# Filter and analyze
categories = sorted(df['category'].dropna().unique())
selected_category = st.sidebar.selectbox("Filter by category", options=["All"] + categories, index=0)
if selected_category != "All":
    df = df[df['category'] == selected_category]

# Analyze top projects (use cached/loaded data)
analyzer = DefiAnalyzer(None)
top_df = df.nlargest(top_n, 'score').reset_index(drop=True)
report = analyzer.detailed_report(top_df)
top_str = top_df.to_string(index=False)

# UI cards
st.subheader("📈 Snapshot")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Protocols (filtered)", len(df), delta=f"Top {top_n}")
col2.metric("Avg TVL", f"${df['tvl'].mean():,.0f}", delta=f"${df['tvl'].max():,.0f} max")
col3.metric("Avg Score", f"{df['score'].mean():.2f}", delta=f"{df['score'].max():.2f} max")
col4.metric("Top Category", top_df.iloc[0]['category'] if not top_df.empty else "—")

st.markdown(f"**Last updated:** {datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')}")

# Charts section
st.subheader("📊 Visual Analytics")

with st.expander("TVL ranking (click to expand)", expanded=True):
    fig_tvl = px.bar(top_df, x='name', y='tvl', title="TVL Ranking", color='score', color_continuous_scale='viridis')
    fig_tvl.update_layout(height=420)
    st.plotly_chart(fig_tvl, use_container_width=True)

with st.expander("Score radar (for top projects)"):
    fig_radar = go.Figure()
    max_tvl = top_df['tvl'].max() if not top_df.empty else 1
    for _, row in top_df.iterrows():
        fig_radar.add_trace(
            go.Scatterpolar(
                r=[row['score'], row['change_1d'] + 10, row['tvl'] / max_tvl * 10],
                theta=['Score', 'Growth (1d)', 'TVL normalized'],
                fill='toself',
                name=row['name'],
            )
        )
    fig_radar.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 10])), showlegend=True, title="Project Score Radar")
    st.plotly_chart(fig_radar, use_container_width=True)

# Detailed outputs
st.subheader("📋 Research Output")
with st.expander("Full analysis report (text)", expanded=False):
    st.code(report)

if show_raw:
    with st.expander("Raw data table", expanded=False):
        st.dataframe(df.sort_values('score', ascending=False).reset_index(drop=True))

# AI recommendation
st.subheader("🤖 AI Recommendation")
try:
    rec = get_recommendation(report, top_str)
    st.markdown(f"**🎯 Recommended Project:** {rec.get('recommendation', 'N/A')}")
    st.markdown(f"**✅ Why:** {rec.get('reason', 'N/A')}")
    st.markdown(f"**⚠️ Risks:** {rec.get('risks', 'N/A')}")
except Exception as e:
    st.error(f"Unable to get AI recommendation: {e}")

# Project detail explorer
st.subheader("🔍 Project Detail Explorer")
selected_project = st.selectbox(
    "Select a project to inspect", top_df['name'].tolist(), index=0 if not top_df.empty else None
)
if selected_project:
    project_info = top_df[top_df['name'] == selected_project].iloc[0]
    st.markdown(f"**Category:** {project_info['category']}")
    st.markdown(f"**TVL:** ${project_info['tvl']:,.0f}")
    st.markdown(f"**24h change:** {project_info['change_1d']:.2f}%")
    st.markdown(f"**Score:** {project_info['score']:.2f}")
    if project_info.get('url'):
        st.markdown(f"**URL:** [{project_info['url']}]({project_info['url']})")
    if project_info.get('description'):
        st.markdown(f"**Description:** {project_info['description']}")

# Optional on-chain sampling
if show_onchain:
    st.subheader("🧭 On-chain data sample")
    try:
        onchain = get_onchain_snapshot()
        st.json(onchain)
    except Exception as e:
        st.error(f"On-chain metrics failed: {e}")

# Bottom notes
st.markdown("---")
st.caption("Powered by DefiLlama, Aptos SDK, OpenAI | Refresh sidebar button to reload data")

# Backend CLI section
with st.expander("🔗 Backend CLI (run locally)", expanded=False):
    st.code(
        """
cd aptos-defi-agent
venv\\Scripts\\activate
python main.py --test-fetch
python main.py
        """
    )

if __name__ == "__main__":
    pass

