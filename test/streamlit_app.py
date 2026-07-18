# import streamlit as st
# from datetime import datetime
# from app.session import SmartTutorSession

# st.set_page_config(
#     page_title="Smart Tutor",
#     page_icon="🎓",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # ----------------------------
# # Custom CSS for creative UI
# # ----------------------------
# st.markdown("""
# <style>
#     .stApp {
#         background: linear-gradient(135deg, #0f172a, #111827, #1e293b);
#         color: white;
#     }

#     .main-title {
#         font-size: 3rem;
#         font-weight: 800;
#         text-align: center;
#         margin-bottom: 0.3rem;
#         background: linear-gradient(90deg, #60a5fa, #a78bfa, #34d399);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         animation: fadeInDown 0.8s ease-in-out;
#     }

#     .subtitle {
#         text-align: center;
#         font-size: 1.1rem;
#         color: #cbd5e1;
#         margin-bottom: 2rem;
#         animation: fadeIn 1.2s ease-in-out;
#     }

#     .glass-card {
#         background: rgba(255, 255, 255, 0.08);
#         border: 1px solid rgba(255, 255, 255, 0.12);
#         border-radius: 20px;
#         padding: 20px;
#         backdrop-filter: blur(10px);
#         box-shadow: 0 8px 24px rgba(0,0,0,0.25);
#         transition: all 0.3s ease;
#         animation: fadeInUp 0.6s ease-in-out;
#     }

#     .glass-card:hover {
#         transform: translateY(-4px);
#         box-shadow: 0 12px 30px rgba(0,0,0,0.35);
#     }

#     .status-pill {
#         display: inline-block;
#         padding: 6px 14px;
#         border-radius: 999px;
#         font-size: 0.85rem;
#         font-weight: 600;
#         margin-right: 8px;
#         background: rgba(96, 165, 250, 0.18);
#         color: #bfdbfe;
#         border: 1px solid rgba(96,165,250,0.3);
#     }

#     .source-box {
#         background: rgba(15, 23, 42, 0.75);
#         border-left: 4px solid #60a5fa;
#         padding: 14px;
#         border-radius: 12px;
#         margin-bottom: 10px;
#         transition: all 0.25s ease;
#     }

#     .source-box:hover {
#         transform: scale(1.01);
#         background: rgba(30, 41, 59, 0.9);
#     }

#     .answer-box {
#         background: rgba(16, 185, 129, 0.10);
#         border: 1px solid rgba(16, 185, 129, 0.25);
#         border-radius: 16px;
#         padding: 18px;
#         margin-top: 10px;
#         animation: fadeInUp 0.5s ease-in-out;
#     }

#     .chat-meta {
#         color: #94a3b8;
#         font-size: 0.9rem;
#         margin-top: 6px;
#     }

#     .small-muted {
#         color: #94a3b8;
#         font-size: 0.9rem;
#     }

#     @keyframes fadeInDown {
#         from { opacity: 0; transform: translateY(-20px); }
#         to { opacity: 1; transform: translateY(0); }
#     }

#     @keyframes fadeInUp {
#         from { opacity: 0; transform: translateY(18px); }
#         to { opacity: 1; transform: translateY(0); }
#     }

#     @keyframes fadeIn {
#         from { opacity: 0; }
#         to { opacity: 1; }
#     }
# </style>
# """, unsafe_allow_html=True)


# # ----------------------------
# # Session state initialization
# # ----------------------------
# if "tutor_session" not in st.session_state:
#     st.session_state.tutor_session = SmartTutorSession()

# if "video_loaded" not in st.session_state:
#     st.session_state.video_loaded = False

# if "video_info" not in st.session_state:
#     st.session_state.video_info = None

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# if "current_url" not in st.session_state:
#     st.session_state.current_url = ""


# # ----------------------------
# # Helpers
# # ----------------------------
# def reset_chat():
#     st.session_state.chat_history = []

# def render_sources(sources):
#     if not sources:
#         st.info("No source chunks available.")
#         return

#     for idx, src in enumerate(sources, start=1):
#         with st.container():
#             st.markdown(f"""
#             <div class="source-box">
#                 <div><strong>Source {idx}</strong></div>
#                 <div class="small-muted">Time: {src['start']}s - {src['end']}s</div>
#                 <div class="small-muted">Distance: {src.get('distance', 'N/A')}</div>
#                 <div style="margin-top: 8px;">{src['text']}</div>
#             </div>
#             """, unsafe_allow_html=True)


# # ----------------------------
# # Sidebar
# # ----------------------------
# with st.sidebar:
#     st.markdown("## ⚙️ Smart Tutor")
#     st.markdown("Turn any video into a study assistant.")

#     st.markdown("---")
#     st.markdown("### Current State")

#     if st.session_state.video_loaded and st.session_state.video_info:
#         st.success("Video processed")
#         st.write(f"**Title:** {st.session_state.video_info['title']}")
#         st.write(f"**Language:** {st.session_state.video_info['language']}")
#         st.write(f"**Chunks:** {st.session_state.video_info['chunk_count']}")
#     else:
#         st.info("No video processed yet")

#     st.markdown("---")

#     if st.button("🧹 Clear Chat", use_container_width=True):
#         reset_chat()
#         st.rerun()

#     if st.button("🔄 Reset Session", use_container_width=True):
#         st.session_state.tutor_session = SmartTutorSession()
#         st.session_state.video_loaded = False
#         st.session_state.video_info = None
#         st.session_state.chat_history = []
#         st.session_state.current_url = ""
#         st.rerun()


# # ----------------------------
# # Header
# # ----------------------------
# st.markdown('<div class="main-title">🎓 Smart Tutor</div>', unsafe_allow_html=True)
# st.markdown(
#     '<div class="subtitle">Ask questions, summarize lectures, and learn from any video with AI-powered retrieval.</div>',
#     unsafe_allow_html=True
# )

# # ----------------------------
# # URL input section
# # ----------------------------
# st.markdown('<div class="glass-card">', unsafe_allow_html=True)
# st.subheader("📺 Process a Video")

# col1, col2 = st.columns([5, 1])

# with col1:
#     video_url = st.text_input(
#         "Enter YouTube URL",
#         value=st.session_state.current_url,
#         placeholder="https://www.youtube.com/watch?v=..."
#     )

# with col2:
#     process_clicked = st.button("Process", use_container_width=True)

# if process_clicked:
#     if not video_url.strip():
#         st.warning("Please enter a valid YouTube URL.")
#     else:
#         st.session_state.current_url = video_url.strip()
#         reset_chat()

#         try:
#             with st.spinner("Downloading, transcribing, chunking, embedding, and indexing video..."):
#                 video_info = st.session_state.tutor_session.load_video(video_url.strip())

#             st.session_state.video_loaded = True
#             st.session_state.video_info = video_info

#             st.success("Video processed successfully.")
#             st.rerun()

#         except Exception as e:
#             st.error(f"Processing failed: {str(e)}")

# st.markdown('</div>', unsafe_allow_html=True)

# # ----------------------------
# # Video info section
# # ----------------------------
# if st.session_state.video_loaded and st.session_state.video_info:
#     info = st.session_state.video_info

#     st.markdown("<br>", unsafe_allow_html=True)
#     st.markdown('<div class="glass-card">', unsafe_allow_html=True)
#     st.subheader("🧠 Processed Video Info")

#     st.markdown(
#         f"""
#         <span class="status-pill">Language: {info['language']}</span>
#         <span class="status-pill">Chunks: {info['chunk_count']}</span>
#         <span class="status-pill">Processed</span>
#         """,
#         unsafe_allow_html=True
#     )

#     st.markdown(f"### {info['title']}")
#     st.markdown(f"**Video ID:** `{info['video_id']}`")
#     st.markdown(f"**Source URL:** {info['source_url']}")
#     st.markdown(f"<div class='chat-meta'>Processed at: {info['processed_at']}</div>", unsafe_allow_html=True)

#     st.markdown('</div>', unsafe_allow_html=True)

# # ----------------------------
# # Chat section
# # ----------------------------
# st.markdown("<br>", unsafe_allow_html=True)
# st.markdown('<div class="glass-card">', unsafe_allow_html=True)
# st.subheader("💬 Chat with the Video")

# if not st.session_state.video_loaded:
#     st.info("Process a video first, then start asking questions.")
# else:
#     user_question = st.chat_input("Ask something about the processed video...")

#     if user_question:
#         timestamp = datetime.now().strftime("%H:%M:%S")

#         try:
#             with st.spinner("Thinking..."):
#                 result = st.session_state.tutor_session.ask(user_question)

#             st.session_state.chat_history.append({
#                 "question": user_question,
#                 "answer": result["answer"],
#                 "sources": result["sources"],
#                 "time": timestamp
#             })

#         except Exception as e:
#             st.error(f"Question answering failed: {str(e)}")

#     # Display history
#     for item in st.session_state.chat_history:
#         with st.chat_message("user"):
#             st.markdown(item["question"])
#             st.markdown(f"<div class='chat-meta'>Asked at {item['time']}</div>", unsafe_allow_html=True)

#         with st.chat_message("assistant"):
#             st.markdown(f"<div class='answer-box'>{item['answer']}</div>", unsafe_allow_html=True)

#             with st.expander("View source chunks"):
#                 render_sources(item["sources"])

# st.markdown('</div>', unsafe_allow_html=True)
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
    st.markdown("Paste a YouTube link below to get started 💖")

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
