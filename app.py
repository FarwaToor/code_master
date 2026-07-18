"""
🎀 Smart Tutor - Cute Streamlit UI 🎀
Run with: streamlit run app.py
Requires: streamlit (pip install streamlit)
Also needs your existing modules: app.session, app.pipeline, app.rag
"""

import streamlit as st
from app.session import SmartTutorSession

# ─────────────────────────────────────────────
# Page config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Smart Tutor 🎀",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# Custom CSS — pastel, cute, soft shadows
# ─────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;600;700&family=Fredoka:wght@500;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Quicksand', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #ffeef7 0%, #fff5e6 50%, #e8f4ff 100%);
        background-attachment: fixed;
    }

    h1, h2, h3 {
        font-family: 'Fredoka', sans-serif !important;
        color: #6b4f7c !important;
    }

    /* Cute card */
    .cute-card {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(10px);
        border-radius: 24px;
        padding: 24px;
        box-shadow: 0 8px 24px rgba(255, 182, 193, 0.25);
        border: 2px solid rgba(255, 192, 203, 0.4);
        margin-bottom: 16px;
    }

    /* Source bubble */
    .source-bubble {
        background: linear-gradient(135deg, #fff0f5 0%, #fef6ff 100%);
        border-left: 4px solid #ff9ec7;
        border-radius: 16px;
        padding: 14px 18px;
        margin: 10px 0;
        box-shadow: 0 4px 12px rgba(255, 158, 199, 0.15);
    }

    .time-pill {
        display: inline-block;
        background: linear-gradient(135deg, #ffb6d9, #ffd6a5);
        color: white;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-right: 8px;
    }

    .distance-pill {
        display: inline-block;
        background: rgba(155, 200, 255, 0.4);
        color: #4a6b8c;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #ff9ec7 0%, #ffc1a1 100%);
        color: white;
        border: none;
        border-radius: 999px;
        padding: 10px 28px;
        font-weight: 600;
        font-family: 'Quicksand', sans-serif;
        box-shadow: 0 4px 14px rgba(255, 158, 199, 0.4);
        transition: all 0.2s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 18px rgba(255, 158, 199, 0.55);
    }

    /* Inputs */
    .stTextInput > div > div > input,
    .stTextArea textarea {
        border-radius: 16px !important;
        border: 2px solid #ffd6e8 !important;
        padding: 12px !important;
        font-family: 'Quicksand', sans-serif !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea textarea:focus {
        border-color: #ff9ec7 !important;
        box-shadow: 0 0 0 3px rgba(255, 158, 199, 0.2) !important;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #fff0f5 0%, #f0f8ff 100%);
    }

    /* Chat messages */
    .user-msg {
        background: linear-gradient(135deg, #ffe0ec, #ffd6a5);
        padding: 12px 18px;
        border-radius: 20px 20px 4px 20px;
        margin: 8px 0 8px auto;
        max-width: 80%;
        box-shadow: 0 2px 8px rgba(255, 158, 199, 0.2);
    }
    .bot-msg {
        background: white;
        padding: 14px 20px;
        border-radius: 20px 20px 20px 4px;
        margin: 8px auto 8px 0;
        max-width: 90%;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        border: 2px solid #e8d5ff;
        color: #333333;
    }

    /* Hide streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────
# Session state init
# ─────────────────────────────────────────────
if "session" not in st.session_state:
    st.session_state.session = SmartTutorSession()
if "video_loaded" not in st.session_state:
    st.session_state.video_loaded = False
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []  # list of {q, a, sources}

# ─────────────────────────────────────────────
# Header
# ─────────────────────────────────────────────
st.markdown(
    """
    <div style="text-align:center; padding: 20px 0;">
        <h1 style="font-size: 3rem; margin-bottom: 0;">🌸 Smart Tutor 🎀</h1>
        <p style="color: #9b7baa; font-size: 1.1rem; margin-top: 4px;">
            ✨ Chat with any YouTube video — your cute AI study buddy ✨
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────
# Sidebar — load video
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🎬 Load a video")
    st.markdown('<p style="color:#7a4a8a; font-weight:600; margin-top:-6px;">Paste a YouTube link below to get started 💖</p>', unsafe_allow_html=True)

    url = st.text_input(
        "YouTube URL",
        placeholder="https://youtube.com/watch?v=...",
        label_visibility="collapsed",
    )

    if st.button("🌟 Load Video", use_container_width=True):
        if not url.strip():
            st.warning("Please paste a YouTube URL first 🥺")
        else:
            with st.spinner("✨ Processing your video... this might take a moment ✨"):
                try:
                    info = st.session_state.session.load_video(url.strip())
                    st.session_state.video_loaded = True
                    st.session_state.video_info = info
                    st.session_state.chat_history = []
                    st.success("Video loaded! 🎉")
                except Exception as e:
                    st.error(f"Oops! Something went wrong 💔\n\n{e}")

    if st.session_state.video_loaded:
        info = st.session_state.video_info
        st.markdown("---")
        st.markdown("### 📺 Current Video")
        st.markdown(
            f"""
            <div class="cute-card" style="padding: 16px;">
                <div style="font-weight:600; color:#6b4f7c; margin-bottom:8px;">
                    🎀 {info['title']}
                </div>
                <div style="font-size:0.85rem; color:#9b7baa;">
                    🆔 <code style="background:#fff0f5; padding:2px 6px; border-radius:6px;">{info['video_id']}</code>
                </div>
                <div style="font-size:0.85rem; color:#9b7baa; margin-top:4px;">
                    🌍 Language: <b>{info['language']}</b>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        try:
            st.video(f"https://www.youtube.com/watch?v={info['video_id']}")
        except Exception:
            pass

        if st.button("🗑️ Clear chat", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()

# ─────────────────────────────────────────────
# Main content
# ─────────────────────────────────────────────
if not st.session_state.video_loaded:
    st.markdown(
        """
        <div class="cute-card" style="text-align:center; padding: 60px 24px;">
            <div style="font-size: 4rem;">🌷</div>
            <h2>Welcome, friend!</h2>
            <p style="color:#9b7baa; font-size: 1.05rem;">
                Paste a YouTube URL in the sidebar to start learning together ✨<br>
                I'll watch the video for you and answer all your questions 💕
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    # Chat history display
    st.markdown("### 💬 Your conversation")

    if not st.session_state.chat_history:
        st.markdown(
            """
            <div class="cute-card" style="text-align:center;">
                <div style="font-size: 2.5rem;">🐰</div>
                <p style="color:#9b7baa;">No questions yet — ask me anything about the video!</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    for i, turn in enumerate(st.session_state.chat_history):
        st.markdown(
            f'<div class="user-msg">🙋‍♀️ {turn["q"]}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="bot-msg">🌸 {turn["a"]}</div>',
            unsafe_allow_html=True,
        )

        if turn.get("sources"):
            with st.expander(f"📚 View {len(turn['sources'])} source(s)", expanded=False):
                for src in turn["sources"]:
                    st.markdown(
                        f"""
                        <div class="source-bubble">
                            <div style="margin-bottom: 8px;">
                                <span class="time-pill">⏱ {src['start']} → {src['end']}</span>
                                <span class="distance-pill">📏 {src['distance']:.3f}</span>
                            </div>
                            <div style="color:#5a4a6b; line-height:1.5;">
                                {src['text']}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

    # Question input — sticky at bottom
    st.markdown("---")
    with st.form("ask_form", clear_on_submit=True):
        col1, col2 = st.columns([5, 1])
        with col1:
            question = st.text_input(
                "Ask",
                placeholder="What would you like to know? 💭",
                label_visibility="collapsed",
            )
        with col2:
            submitted = st.form_submit_button("Ask 💌", use_container_width=True)

    if submitted and question.strip():
        with st.spinner("🌷 Thinking..."):
            try:
                result = st.session_state.session.ask(question.strip())
                st.session_state.chat_history.append({
                    "q": question.strip(),
                    "a": result["answer"],
                    "sources": result.get("sources", []),
                })
                st.rerun()
            except Exception as e:
                st.error(f"Oh no! 💔 {e}")

# ─────────────────────────────────────────────
# Footer
# ─────────────────────────────────────────────
st.markdown(
    """
    <div style="text-align:center; padding: 30px 0 10px; color:#b89bc7; font-size:0.85rem;">
        Made with 💖 and lots of 🍡 · Smart Tutor
    </div>
    """,
    unsafe_allow_html=True,
)
