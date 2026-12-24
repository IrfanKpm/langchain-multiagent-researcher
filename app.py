import streamlit as st
from datetime import datetime

from src.pipelines.pipeline import run_research_pipeline

st.set_page_config(
    page_title="ResearchAI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .main-title {
        font-size: 2.5rem;
        font-weight: 750;
        margin-bottom: 0;
    }

    .subtitle {
        color: #888888;
        font-size: 1rem;
        margin-bottom: 2rem;
    }

    .report-container {
        padding: 25px;
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 12px;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

if "research_result" not in st.session_state:
    st.session_state.research_result = None

with st.sidebar:
    st.title("🔬 ResearchAI")
    st.caption("Multi-Agent Research System")
    st.divider()
    st.markdown("### Research Pipeline")
    st.markdown("""
    1. 🔎 Search Agent
    2. 📖 Reader Agent
    3. ✍️ Writer Chain
    4. 🧐 Critic Chain
    """)
    st.divider()
    st.caption("Powered by LangChain + Gemini + Tavily")

st.markdown(
    '<p class="main-title">AI Research Assistant</p>',
    unsafe_allow_html=True
)
st.markdown(
    '<p class="subtitle">Search, analyze and generate structured research reports.</p>',
    unsafe_allow_html=True
)

with st.container(border=True):
    st.subheader("Start New Research")
    with st.form("research_form"):
        topic = st.text_area(
            "Research Topic",
            placeholder="Example: Impact of Artificial Intelligence in Modern Healthcare",
            height=100
        )
        submitted = st.form_submit_button(
            "🚀 Generate Research Report",
            type="primary",
            use_container_width=True
        )
    if submitted:
        if not topic.strip():
            st.warning("Please enter a research topic.")
        else:
            try:
                with st.spinner(
                    "ResearchAI is searching, reading, writing and reviewing..."
                ):
                    result = run_research_pipeline(topic.strip())
                    st.session_state.research_result = result
                st.success("Research report generated successfully!")
            except Exception as e:
                st.error(f"Research pipeline failed: {str(e)}")

result = st.session_state.research_result
if result:
    st.divider()
    st.markdown("## 📄 Research Report")
    st.caption(
        f"Topic: {result['topic']} | "
        f"Generated: {datetime.now().strftime('%d %b %Y, %I:%M %p')}"
    )
    st.markdown('<div class="report-container">', unsafe_allow_html=True)
    st.markdown(result["report"])
    st.markdown('</div>', unsafe_allow_html=True)
    st.download_button(
        label="📥 Download Research Note (.md)",
        data=f"# {result['topic']}\n\n{result['report']}",
        file_name="research_report.md",
        mime="text/markdown",
        use_container_width=True
    )
    st.divider()
    st.markdown("## 🧐 Critic Evaluation")
    st.markdown(result["feedback"])
    st.divider()
    st.markdown("## 🔍 Research Sources & Extraction")
    with st.expander("View Search Results"):
        st.markdown(result["search_results"])
    with st.expander("View Scraped Research Content"):
        st.markdown(result["scraped_content"])
    complete_note = f"""
# Research Report: {result['topic']}

## Final Report

{result['report']}

---

## Critic Evaluation

{result['feedback']}

---

## Search Results

{result['search_results']}

---

## Scraped Research

{result['scraped_content']}
"""
    st.download_button(
        label="📚 Download Complete Research Notes",
        data=complete_note,
        file_name="complete_research_notes.md",
        mime="text/markdown",
        use_container_width=True
    )
else:
    st.info("Enter a research topic above to generate your first report.")
