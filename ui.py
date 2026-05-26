import streamlit as st
import httpx
import time

# Top-tier premium page bounds config
st.set_page_config(
    page_title="Schema Compiler",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom injection layer for an elite, unified tech workspace
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&family=Geist+Mono:wght@400;500&display=swap');
    
    /* Core Deep Dark Void Canvas */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        font-family: 'Geist', sans-serif;
        background-color: #050608 !important;
        color: #888d96;
    }
    
    /* Premium Borderless Minimal Sidebar */
    [data-testid="stSidebar"] {
        background-color: #090a0f !important;
        border-right: 1px solid #12141c;
    }
    
    /* App Canvas Header Structure */
    .header-badge {
        font-family: 'Geist Mono', monospace;
        font-size: 0.7rem;
        background: rgba(59, 130, 246, 0.08);
        border: 1px solid rgba(59, 130, 246, 0.2);
        color: #3b82f6;
        padding: 0.2rem 0.5rem;
        border-radius: 4px;
        display: inline-block;
        margin-bottom: 0.75rem;
        font-weight: 500;
    }
    .app-title {
        font-size: 1.85rem;
        font-weight: 500;
        color: #f3f4f6;
        letter-spacing: -0.025em;
    }
    .app-subtitle {
        font-size: 0.95rem;
        color: #4b5260;
        margin-bottom: 2rem;
    }
    
    /* The Unified Terminal Architecture */
    .ide-frame {
        background: #0b0c10;
        border: 1px solid #141722;
        border-radius: 10px;
        margin-bottom: 1.5rem;
        box-shadow: 0 20px 40px rgba(0,0,0,0.4);
    }
    .ide-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: #0e1017;
        padding: 0.75rem 1.25rem;
        border-bottom: 1px solid #141722;
        border-top-left-radius: 9px;
        border-top-right-radius: 9px;
    }
    .ide-dots {
        display: flex;
        gap: 6px;
    }
    .ide-dot {
        width: 9px;
        height: 9px;
        border-radius: 50%;
        background: #1c1f2e;
    }
    .ide-tab {
        font-family: 'Geist Mono', monospace;
        font-size: 0.75rem;
        color: #61687a;
        font-weight: 500;
        letter-spacing: 0.03em;
    }
    .ide-body {
        padding: 1.25rem;
    }
    
    /* Elite Inline Execution Trigger Button Override */
    div.stButton > button {
        background: linear-gradient(180deg, #1d4ed8 0%, #1e40af 100%) !important;
        color: #ffffff !important;
        font-family: 'Geist', sans-serif !important;
        font-weight: 500 !important;
        font-size: 0.8rem !important;
        letter-spacing: 0.01em;
        border: 1px solid #2563eb !important;
        border-radius: 5px !important;
        padding: 0.4rem 1.2rem !important;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
        box-shadow: 0 2px 8px rgba(37, 99, 235, 0.2);
    }
    div.stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 16 rgba(37, 99, 235, 0.4);
        border-color: #3b82f6 !important;
    }
    
    /* Elegant Bento Micro Telemetry Boxes */
    .bento-row {
        display: flex;
        gap: 0.75rem;
        margin-bottom: 1.25rem;
    }
    .bento-cell {
        flex: 1;
        background: #0e1017;
        border: 1px solid #141722;
        border-radius: 6px;
        padding: 0.6rem 1rem;
    }
    .bento-label {
        font-size: 0.65rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #4b5260;
        font-weight: 500;
    }
    .bento-value {
        font-size: 1.2rem;
        font-weight: 500;
        color: #f3f4f6;
        font-family: 'Geist Mono', monospace;
        margin-top: 0.1rem;
    }
    
    /* Native input resets to prevent background bleeding */
    div[data-testid="stTextArea"] textarea {
        background-color: transparent !important;
        color: #e5e7eb !important;
        font-family: 'Geist Mono', monospace !important;
        font-size: 0.85rem !important;
        border: none !important;
        outline: none !important;
        padding: 0 !important;
    }
    div[data-testid="stTextArea"] {
        border: none !important;
        background: transparent !important;
    }
    
    /* Status Badge styling */
    .node-status {
        padding: 0.2rem 0.45rem;
        background: rgba(16, 185, 129, 0.04);
        border: 1px solid rgba(16, 185, 129, 0.15);
        color: #10b981;
        font-size: 0.7rem;
        font-family: 'Geist Mono', monospace;
        border-radius: 4px;
        font-weight: 500;
        display: inline-block;
    }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR CONFIGURATION ---
with st.sidebar:
    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
    st.markdown("##### Configuration Engine")
    st.write("##")
    
    selected_model = st.selectbox(
        "Hardware Router Model",
        ["llama3.2", "llama3.1"],
        index=0
    )
    
    st.write("---")
    st.markdown("##### Topography Network")
    
    try:
        with httpx.Client() as client:
            health_check = client.get("http://127.0.0.1:8000/health", timeout=2.0)
            if health_check.status_code == 200:
                st.markdown('<div class="node-status">LOCAL_INFRA_STABLE</div>', unsafe_allow_html=True)
                st.caption(f"Inference vectors routing locally to active model cluster.")
            else:
                st.error("Vector Node Outage")
    except Exception:
        st.error("API Gateway Offline")

# --- MAIN INDUSTRIAL CANVAS ---
st.markdown('<div class="header-badge">ENGINE PIPELINE V2.0</div>', unsafe_allow_html=True)
st.markdown('<div class="app-title">Structured Schema Compiler</div>', unsafe_allow_html=True)
st.markdown('<div class="app-subtitle">Ingest unformatted natural language matrices and extract deterministic data types completely offline.</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1.0, 1.0], gap="large")

with col1:
    # Source Code Terminal Window Wrapper
    st.markdown("""
        <div class="ide-frame">
            <div class="ide-header">
                <div class="ide-dots"><div class="ide-dot"></div><div class="ide-dot"></div><div class="ide-dot"></div></div>
                <div class="ide-tab">payload_buffer.src</div>
                <div></div>
            </div>
            <div class="ide-body">
    """, unsafe_allow_html=True)
    
    default_text = (
        "My name is Sarah Connor. I am a 34-year-old Cybersecurity Engineer. "
        "I specialize in Python, Rust, and Bash scripting. Currently, I work full-time "
        "as a Senior SecOps Architect leading threat modeling teams."
    )
    
    user_input = st.text_area(
        label="Input Area Block",
        value=default_text,
        height=260,
        label_visibility="collapsed"
    )
    
    st.markdown("</div></div>", unsafe_allow_html=True)
    
    # Action button aligned cleanly directly beneath the source panel
    trigger_btn = st.button("Compile Object Schema", use_container_width=True)

with col2:
    if trigger_btn and user_input:
        if not user_input.strip():
            st.error("Compilation context empty.")
        else:
            st.markdown("""
                <div class="ide-frame">
                    <div class="ide-header">
                        <div class="ide-dots"><div class="ide-dot"></div><div class="ide-dot"></div><div class="ide-dot"></div></div>
                        <div class="ide-tab">validated_object.json</div>
                        <div></div>
                    </div>
                    <div class="ide-body">
            """, unsafe_allow_html=True)
            
            with st.spinner("Compiling structural constraints..."):
                start_time = time.time()
                
                try:
                    # Enforce fresh request streams by passing headers that bypass caching layers
                    with httpx.Client(headers={"Cache-Control": "no-cache"}) as client:
                        response = client.post(
                            "http://127.0.0.1:8000/extract-profile",
                            json={"text": str(user_input).strip()},
                            timeout=60.0
                        )
                    
                    end_time = time.time()
                    latency = end_time - start_time
                    
                    if response.status_code == 200:
                        extracted_json = response.json()
                        
                        # High-End Bento Telemetry Row
                        token_estimate = len(user_input.split()) + 50
                        tps = token_estimate / latency if latency > 0 else 0
                        
                        st.markdown(f"""
                            <div class="bento-row">
                                <div class="bento-cell">
                                    <div class="bento-label">Compute Time</div>
                                    <div class="bento-value">{latency:.3f}s</div>
                                </div>
                                <div class="bento-cell">
                                    <div class="bento-label">Throughput Speed</div>
                                    <div class="bento-value">{tps:.1f} t/s</div>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                        
                        st.json(extracted_json)
                        
                    else:
                        st.error(f"Compilation Execution Failure: {response.text}")
                        
                except Exception as e:
                    st.error(f"Gateway transport pipeline layer breakdown: {str(e)}")
                    
            st.markdown("</div></div>", unsafe_allow_html=True)
    else:
        # High-end empty placeholder slate matching the exact structural depth
        st.markdown("""
            <div class="ide-frame">
                <div class="ide-header">
                    <div class="ide-dots"><div class="ide-dot"></div><div class="ide-dot"></div><div class="ide-dot"></div></div>
                    <div class="ide-tab">validated_object.json</div>
                    <div></div>
                </div>
                <div class="ide-body" style="padding: 6.25rem 0; text-align: center; font-family: 'Geist Mono', monospace; font-size: 0.75rem; color: #323742; letter-spacing: 0.01em;">
                    // Awaiting source pipeline compilation trigger runtime initialization...
                </div>
            </div>
        """, unsafe_allow_html=True)