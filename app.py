import streamlit as st
from ai_handlers import get_multi_ai_responses
from PIL import Image

# 🟢 GLOBAL ENGINE WORKSPACE CONTEXT CONFIGURATION
st.set_page_config(page_title="Premium Multi-AI Production Workspace", page_icon="🟢", layout="wide")

# 🎨 ADVANCED CUSTOM CSS FOR CLEAN WHITE SIDEBAR LAYOUT
st.markdown("""
    <style>
    /* Default panels and header cleanup */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    
    /* Main body background */
    .stApp {
        background-color: #efeae2;
    }
    
    /* 🛠️ THE CRITICAL SIDEBAR WHITE BACKGROUND FIX */
    section[data-testid="stSidebar"] {
        background-color: #ffffff !important;
        border-right: 1px solid #e0e0e0 !important;
    }
    
    /* Sidebar Text & Radio Buttons styling for High Contrast Visibility */
    section[data-testid="stSidebar"] .stMarkdown p {
        color: #111b21 !important;
        font-weight: bold !important;
    }
    div[data-testid="stSidebarRadio"] label {
        color: #111b21 !important;
        font-size: 16px !important;
    }
    
    /* Dedicated Scroll padding to prevent input bar intersection */
    .chat-scroll-area {
        margin-bottom: 240px;
        padding-bottom: 20px;
    }
    
    /* WhatsApp Dark-Green Inspired Bubble Elements */
    .user-bubble {
        background-color: #d9fdd3;
        color: #111b21;
        padding: 12px 16px;
        border-radius: 15px 0px 15px 15px;
        margin-left: auto;
        max-width: 65%;
        text-align: left;
        box-shadow: 0 1px 1.5px rgba(0,0,0,0.15);
        font-size: 16px;
        margin-bottom: 12px;
    }
    
    .whatsapp-card {
        background-color: #ffffff;
        border-radius: 12px;
        padding: 16px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.08);
        border-left: 5px solid #075e54;
        margin-bottom: 15px;
    }
    
    .ai-header {
        font-size: 15px;
        font-weight: bold;
        color: #075e54;
        margin-bottom: 6px;
    }
    
    /* 🔒 LOCKED POSITION FIXED BOTTOM ACTION PANEL */
    .fixed-bottom-panel {
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        background-color: #f0f2f5;
        padding: 15px 40px 20px 40px;
        box-shadow: 0 -5px 15px rgba(0,0,0,0.08);
        z-index: 99999;
    }
    
    div[data-testid="stHorizontalBlock"] {
        align-items: center !important;
    }
    </style>
""", unsafe_allow_html=True)

# System Engines Configuration Structure
model_mapping = {
    "🚀 All Tools Group": "ALL_TOOLS",
    "🧠 Auto AI Cascade": "AUTO_AI",
    "🦙 Meta Llama 3.3": "Meta Llama 3.3",
    "✨ Google Gemma 2": "Google Gemma 2",
    "🦊 Mistral Mixtral": "Mixtral 8x7B"
}
logos = {
    "Meta Llama 3.3": "🦙 Meta Llama 3.3",
    "Google Gemma 2": "✨ Google Gemma 2",
    "Mixtral 8x7B": "🦊 Mistral Mixtral"
}

# Persistent Memory Cache Initialization
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "uploader_visible" not in st.session_state:
    st.session_state.uploader_visible = False

# ─── NAVIGATION SIDEBAR (NOW PURE WHITE & HIGH VISIBILITY) ───
with st.sidebar:
    st.markdown("### 🟢 Workspace Navigator")
    st.markdown("---")
    app_page = st.radio(
        "Select Active Context:",
        options=["🏠 Home Dashboard", "💬 Multi-AI Workspace Box"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("<p style='text-align: center; font-size: 12px; color: #555;'>System Engine V3.2</p>", unsafe_allow_html=True)


# 🏠 PAGE CONTEXT 1: HOME DASHBOARD MANAGEMENT
if app_page == "🏠 Home Dashboard":
    st.title("🟢 Premium Multi-AI Workspace")
    st.markdown("<p style='font-size:18px; color:#075e54; font-weight:bold;'>100% Free Parallel AI Engines Dashboard</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    ### 📘 About the Production Workspace Environment
    Welcome to the elite multi-model parallel evaluation suite. This platform enables real-time synchronization execution across multiple high-performance neural language processing architectures simultaneously.
    
    #### ⚙️ Standard Deployment Core Modules Details:
    * **🚀 All Tools Group Mode:** Dispatches input data streams into all underlying models in parallel view layout boxes instantly.
    * **🧠 Auto AI Cascade Mode:** Chains context output structures consecutively to produce maximum verification depth.
    * **🦙 Standalone Model Execution Blocks:** Target custom isolated computational layers based on demands.
    
    #### 📊 System Operational Framework Limits:
    """)
    
    st.table({
        "Engine Target Cluster": ["Meta Llama 3.3", "Google Gemma 2", "Mistral Mixtral 8x7B"],
        "Execution Track Type": ["Parallel Parallel", "Parallel Parallel", "Parallel Parallel"],
        "Cost Structure Rate": ["100% Free Access", "100% Free Access", "100% Free Access"],
        "Operational Health Status": ["Active & Safe", "Active & Safe", "Active & Safe"]
    })


# 💬 PAGE CONTEXT 2: HIGH PERFORMANCE LIVE CHAT BOX LAYER
elif app_page == "💬 Multi-AI Workspace Box":
    st.title("💬 Multi-AI Workspace Box Interface")
    st.markdown("---")
    
    # Callback action engine submission algorithm
    def trigger_ai_submission():
        query_text = st.session_state.text_input_field_key.strip()
        uploaded_file = st.session_state.get("workspace_file_widget")
        selected_display_modes = st.session_state.multi_selector_key
        
        if (query_text or uploaded_file is not None) and selected_display_modes:
            text_payload = query_text if query_text else "Dispatched pipeline media diagnostics context asset metadata."
            
            final_selected_engines = []
            context_chain_flag = False
            backend_modes = [model_mapping[mode] for mode in selected_display_modes]
            
            if "ALL_TOOLS" in backend_modes:
                final_selected_engines = ["Meta Llama 3.3", "Google Gemma 2", "Mixtral 8x7B"]
            else:
                if "AUTO_AI" in backend_modes:
                    context_chain_flag = True
                    final_selected_engines.extend(["Meta Llama 3.3", "Google Gemma 2"])
                for model in ["Meta Llama 3.3", "Google Gemma 2", "Mixtral 8x7B"]:
                    if model in backend_modes and model not in final_selected_engines:
                        final_selected_engines.append(model)
                        
            if not final_selected_engines:
                final_selected_engines = ["Meta Llama 3.3"]
                
            img_object = None
            if uploaded_file is not None:
                img_object = Image.open(uploaded_file)
                
            current_responses = get_multi_ai_responses(text_payload, final_selected_engines, context_chain=context_chain_flag)
            
            st.session_state.chat_history.append({
                "query": text_payload,
                "image": img_object,
                "responses": current_responses
            })
            
            st.session_state.uploader_visible = False
            # The form uses clear_on_submit=True, so we do not mutate the text_input widget key here.
            
    # ─── DISPLAY LOGGED CONVERSATION HISTORY TIMELINE ───
    st.markdown('<div class="chat-scroll-area">', unsafe_allow_html=True)
    chat_container = st.container()
    with chat_container:
        for chat in st.session_state.chat_history:
            st.markdown(f'<div class="user-bubble">{chat["query"]}</div>', unsafe_allow_html=True)
            if chat.get("image"):
                st.image(chat["image"], width=240)
            
            ai_keys = list(chat["responses"].keys())
            if ai_keys:
                cols = st.columns(len(ai_keys))
                for idx, ai_name in enumerate(ai_keys):
                    with cols[idx]:
                        st.markdown(f"""
                            <div class="whatsapp-card">
                                <div class="ai-header">{logos.get(ai_name, ai_name)}</div>
                                <div>{chat["responses"][ai_name]}</div>
                            </div>
                        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ─── 🔥 THE SECURE FIXED BOTTOM PANEL ───
    st.markdown('<div class="fixed-bottom-panel">', unsafe_allow_html=True)
    
    uploaded_file = None
    if st.session_state.uploader_visible:
        st.markdown("<div style='background-color:#ffffff; padding:10px; border-radius:8px; margin-bottom:10px; border:2px dashed #075e54;'>", unsafe_allow_html=True)
        uploaded_file = st.file_uploader("Upload System Source File:", type=["png", "jpg", "jpeg"], label_visibility="collapsed", key="workspace_file_widget")
        st.markdown("</div>", unsafe_allow_html=True)
        
    input_row_cols = st.columns([0.6, 10.2, 1.2])
    
    with input_row_cols[0]:
        if st.button("➕", key="independent_plus_action", use_container_width=True):
            st.session_state.uploader_visible = not st.session_state.uploader_visible
            st.rerun()
            
    with input_row_cols[1]:
        with st.form(key="safe_input_execution_form", clear_on_submit=True):
            sub_form_cols = st.columns([10.5, 1.5])
            with sub_form_cols[0]:
                st.text_input("Type message here...", placeholder="Type your message here...", label_visibility="collapsed", key="text_input_field_key")
            with sub_form_cols[1]:
                submit_fired = st.form_submit_button("🚀 Send", type="primary", use_container_width=True)
                if submit_fired:
                    trigger_ai_submission()
                    st.rerun()
                    
    st.markdown("<div style='margin-top:10px;'></div>", unsafe_allow_html=True)
    mode_row_cols = st.columns([5.5, 6.5])
    
    with mode_row_cols[0]:
        st.multiselect(
            "Select Engines:",
            options=["🚀 All Tools Group", "🧠 Auto AI Cascade", "🦙 Meta Llama 3.3", "✨ Google Gemma 2", "🦊 Mistral Mixtral"],
            default=["🚀 All Tools Group"],
            label_visibility="collapsed",
            key="multi_selector_key"
        )
        
    with mode_row_cols[1]:
        st.markdown("<p style='color:#075e54; font-weight:bold; margin:0; padding-top:6px; font-size:14px;'>Workspace Environment Connected & Active ✅</p>", unsafe_allow_html=True)
        
    st.markdown('</div>', unsafe_allow_html=True)