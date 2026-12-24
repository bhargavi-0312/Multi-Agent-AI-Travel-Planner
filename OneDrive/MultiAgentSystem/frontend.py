import os
import streamlit as st
from datetime import datetime
from langchain_core.messages import HumanMessage
from main import app

# PAGE CONFIGURATION
st.set_page_config(
    page_title="VÉLUNARA | AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

thread_id = "bhargavi"

# STYLING
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, .stApp {
    font-family: 'Inter', sans-serif;
    background: #08140f;
    color: #f3f0e6;
}

.stApp {
    background: linear-gradient(135deg, #08140f, #10251b, #0b1912);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

section[data-testid="stSidebar"] {
    display: none !important;
}

.hero-wrapper {
    position: relative;
    height: 300px;
    overflow: hidden;
    border-radius: 22px;
    margin-bottom: 2rem;
    border: 1px solid rgba(210,174,103,0.35);
}

.hero-bg {
    width: 100%;
    height: 100%;
    object-fit: cover;
    position: absolute;
    inset: 0;
    filter: brightness(0.30);
}

.hero-content {
    position: absolute;
    inset: 0;
    z-index: 2;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 2rem;
}

.hero-badge {
    color: #e4c98f !important;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.15em;
    margin-bottom: 1rem;
}

.hero-title {
    font-size: 3.2rem;
    font-weight: 800;
    color: #fffaf0 !important;
}

.hero-sub {
    color: #e0dfd1 !important;
    font-size: 1rem;
    max-width: 650px;
    line-height: 1.7;
}

.creator {
    margin-top: 20px;
    color: #e0c17e;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 3px;
}

.input-label {
    color: #d8b978;
    font-size: 0.82rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    margin-bottom: 0.7rem;
}

div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #c9a45f, #a77d3d) !important;
    color: #142016 !important;
    border: none !important;
    border-radius: 11px !important;
    padding: 0.8rem 1.5rem !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
}

.stTextArea textarea {
    background: #102219 !important;
    border: 1px solid #38543d !important;
    border-radius: 12px !important;
    color: #f3f0e6 !important;
    font-size: 0.95rem !important;
}

[data-testid="stStatusWidget"] {
    background: #13251a !important;
    border: 1px solid #344d38 !important;
    border-radius: 12px !important;
}

.sec-head {
    margin: 2rem 0 0.75rem;
    padding-bottom: 0.65rem;
    border-bottom: 1px solid #354b38;
}

.sec-head span {
    font-size: 1.15rem;
    font-weight: 700;
    color: #e5d5ae;
}

.metric-row {
    display: flex;
    gap: 1rem;
    margin: 1.5rem 0;
}

.metric-box {
    flex: 1;
    background: #14271b;
    border: 1px solid #344d38;
    border-radius: 13px;
    padding: 1.2rem;
    text-align: center;
}

.metric-val {
    font-size: 1.8rem;
    font-weight: 800;
    color: #d8b978;
}

.metric-lbl {
    font-size: 0.78rem;
    color: #a9b9a7 !important;
}

.final-card {
    background: #14271b;
    border: 1px solid #536b45;
    border-left: 4px solid #c9a45f;
    border-radius: 14px;
    padding: 1.8rem;
    line-height: 1.85;
    color: #e8eadf;
}

.save-bar {
    background: #14271b;
    border: 1px solid #344d38;
    border-radius: 10px;
    padding: 0.85rem 1.2rem;
    color: #c6d2bf;
    margin-top: 0.5rem;
}

#MainMenu, footer, header {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# HERO SECTION
st.html("""
<div class="hero-wrapper">
    <img class="hero-bg"
         src="https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=1400&q=80">

    <div class="hero-content">
        <div class="hero-badge">✦ YOUR AI TRAVEL COMPANION</div>

        <div class="hero-title">✈️ VÉLUNARA</div>

        <div class="hero-sub">
            Your journey, intelligently planned.
            Discover destinations, explore flights,
            find hotels and create unforgettable itineraries.
        </div>

        <div class="creator">
            CREATED BY BHARGAVI AKULA
        </div>
    </div>
</div>
""")


# DESTINATIONS
DESTINATIONS = [
    ("🇯🇵 Tokyo", "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=300&q=70"),
    ("🇫🇷 Paris", "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=300&q=70"),
    ("🇹🇭 Bangkok", "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=300&q=70"),
    ("🇮🇹 Rome", "https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=300&q=70"),
    ("🇦🇪 Dubai", "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=300&q=70")
]

cols = st.columns(5)

for col, (name, img_url) in zip(cols, DESTINATIONS):
    with col:
        st.markdown(f"""
        <div style="border-radius:12px; overflow:hidden;
                    position:relative; height:100px;
                    border:1px solid rgba(210,174,103,0.25);">
            <img src="{img_url}"
                 style="width:100%;height:100%;object-fit:cover;
                        filter:brightness(0.55);">
            <div style="position:absolute;bottom:8px;left:0;
                        right:0;text-align:center;color:#fff;
                        font-size:0.8rem;font-weight:700;">
                {name}
            </div>
        </div>
        """, unsafe_allow_html=True)


# TRIP INPUT
st.markdown(
    "<div class='input-label'>🗺️ DESCRIBE YOUR TRIP</div>",
    unsafe_allow_html=True
)

QUICK = [
    "7-day Japan under ₹2L",
    "Paris trip for 5 days",
    "Dubai weekend trip",
    "Bali backpacking 10 days"
]

qcols = st.columns(len(QUICK))

for qc, label in zip(qcols, QUICK):
    with qc:
        if st.button(label, key=f"q_{label}"):
            st.session_state["trip_query"] = label

user_query = st.text_area(
    "",
    value=st.session_state.get("trip_query", ""),
    placeholder="Plan a complete 7-day Japan trip including flights, hotels and sightseeing...",
    height=100,
    label_visibility="collapsed"
)

generate = st.button(
    "✦ Generate My Travel Plan",
    use_container_width=True
)


# AGENT METADATA
AGENT_META = {
    "flight_agent": ("✈️", "Flight Agent"),
    "hotel_agent": ("🏨", "Hotel Agent"),
    "itinerary_agent": ("🗓️", "Itinerary Agent"),
    "final_agent": ("🧠", "Final Agent"),
}


# GENERATE TRAVEL PLAN
if generate:

    if not user_query.strip():
        st.warning("Please describe your trip first.")

    else:

        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }

        collected = {
            "flight_results": "",
            "hotel_results": "",
            "itinerary": "",
            "final_response": "",
            "llm_calls": 0
        }

        st.markdown("---")

        st.markdown(
            "<div class='sec-head'><span>🤖 Your Travel Plan Is Being Prepared</span></div>",
            unsafe_allow_html=True
        )

        try:

            with st.spinner("✈️ VÉLUNARA is creating your travel plan..."):

                for chunk in app.stream(
                    {
                        "messages": [HumanMessage(content=user_query)],
                        "user_query": user_query,
                        "flight_results": "",
                        "hotel_results": "",
                        "itinerary": "",
                        "llm_calls": 0,
                    },
                    config=config,
                    stream_mode="updates",
                ):

                    for node_name, state_update in chunk.items():

                        icon, label = AGENT_META.get(
                            node_name,
                            ("🔧", node_name)
                        )

                        with st.status(
                            f"{icon} {label}",
                            state="complete",
                            expanded=True
                        ):

                            if node_name == "flight_agent":

                                text = state_update.get(
                                    "flight_results", ""
                                )

                                collected["flight_results"] = text

                                st.markdown(
                                    text or "_No flight data returned._"
                                )

                            elif node_name == "hotel_agent":

                                text = state_update.get(
                                    "hotel_results", ""
                                )

                                collected["hotel_results"] = text

                                st.markdown(
                                    text or "_No hotel data returned._"
                                )

                            elif node_name == "itinerary_agent":

                                text = state_update.get(
                                    "itinerary", ""
                                )

                                collected["itinerary"] = text

                                st.markdown(
                                    text or "_No itinerary generated._"
                                )

                            elif node_name == "final_agent":

                                msgs = state_update.get("messages", [])

                                text = msgs[-1].content if msgs else ""

                                collected["final_response"] = text

                                st.markdown(
                                    text or "_No final response._"
                                )

                            collected["llm_calls"] = state_update.get(
                                "llm_calls",
                                collected["llm_calls"]
                            )

            # METRICS
            st.markdown(f"""
            <div class="metric-row">
                <div class="metric-box">
                    <div class="metric-val">4</div>
                    <div class="metric-lbl">Agents Run</div>
                </div>
                <div class="metric-box">
                    <div class="metric-val">{collected['llm_calls']}</div>
                    <div class="metric-lbl">LLM Calls</div>
                </div>
                <div class="metric-box">
                    <div class="metric-val">✅</div>
                    <div class="metric-lbl">Status</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # FINAL PLAN
            if collected["final_response"]:

                st.markdown(
                    "<div class='sec-head'><span>🧠 Your Final Travel Plan</span></div>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    collected["final_response"]
                )

            else:
                st.warning("The workflow finished, but no final response was returned.")

            # SAVE PLAN
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            filename = f"travel_plan_{timestamp}.md"

            save_dir = os.path.join(
                os.path.dirname(__file__),
                "travel_plans"
            )

            os.makedirs(save_dir, exist_ok=True)

            file_content = f"""# VÉLUNARA Travel Plan

**Created by:** Bhargavi Akula

**Query:** {user_query}

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## ✈️ Flight Information

{collected['flight_results'] or 'N/A'}

## 🏨 Hotel Information

{collected['hotel_results'] or 'N/A'}

## 🗓️ Itinerary

{collected['itinerary'] or 'N/A'}

## 🧠 Final Travel Plan

{collected['final_response'] or 'N/A'}

**LLM Calls:** {collected['llm_calls']}
"""

            with open(
                os.path.join(save_dir, filename),
                "w",
                encoding="utf-8"
            ) as f:
                f.write(file_content)

            # DOWNLOAD
            st.download_button(
                "⬇️ Download Plan",
                data=file_content,
                file_name=filename,
                mime="text/markdown",
                use_container_width=True
            )

            st.success(f"Travel plan saved to travel_plans/{filename}")

        except Exception as e:

            st.error("❌ Travel plan generation failed!")
            st.exception(e)