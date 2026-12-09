from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
import html
import streamlit as st

load_dotenv()

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LangChain Prompt Studio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Main background */
    .stApp { background-color: #0f1117; }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #1a1d27;
        border-right: 1px solid #2d3045;
    }

    /* Cards */
    .prompt-card {
        background: #1a1d27;
        border: 1px solid #2d3045;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
    }

    /* Response box */
    .response-box {
        background: #12151e;
        border: 1px solid #2d3045;
        border-left: 4px solid #6c63ff;
        border-radius: 8px;
        padding: 1.2rem 1.5rem;
        font-family: 'Inter', sans-serif;
        font-size: 0.95rem;
        line-height: 1.7;
        color: #e2e8f0;
        white-space: pre-wrap;
    }

    /* Token badge */
    .badge {
        display: inline-block;
        background: #2d3045;
        color: #a0aec0;
        border-radius: 20px;
        padding: 2px 10px;
        font-size: 0.75rem;
        margin-right: 6px;
    }

    /* Section header */
    .section-label {
        color: #a0aec0;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 0.4rem;
    }

    /* Hide Streamlit branding */
    #MainMenu, footer { visibility: hidden; }
    .block-container { padding-top: 2rem; }
</style>
""", unsafe_allow_html=True)


# ── Provider / model registry ─────────────────────────────────────────────────
PROVIDERS = {
    "OpenAI": {
        "models": ["gpt-4o", "gpt-4o-mini", "gpt-4.1", "gpt-4.1-mini"],
        "icon": "🟢",
    },
    "Anthropic": {
        "models": ["claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5"],
        "icon": "🟠",
    },
    "Google Gemini": {
        "models": ["gemini-2.5-flash", "gemini-2.5-pro", "gemini-2.0-flash"],
        "icon": "🔵",
    },
}


def get_llm(provider: str, model: str, temperature: float, max_tokens: int):
    if provider == "OpenAI":
        return ChatOpenAI(model=model, temperature=temperature, max_tokens=max_tokens)
    elif provider == "Anthropic":
        return ChatAnthropic(model=model, temperature=temperature, max_tokens=max_tokens)
    elif provider == "Google Gemini":
        return ChatGoogleGenerativeAI(model=model, temperature=temperature, max_output_tokens=max_tokens)
    raise ValueError(f"Unknown provider: {provider}")


# ── Session state ─────────────────────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚡ Prompt Studio")
    st.markdown("---")

    st.markdown('<p class="section-label">Provider</p>', unsafe_allow_html=True)
    provider = st.selectbox(
        "Provider",
        list(PROVIDERS.keys()),
        format_func=lambda p: f"{PROVIDERS[p]['icon']}  {p}",
        label_visibility="collapsed",
    )

    st.markdown('<p class="section-label">Model</p>', unsafe_allow_html=True)
    model = st.selectbox("Model", PROVIDERS[provider]["models"], label_visibility="collapsed")

    st.markdown("---")
    st.markdown('<p class="section-label">Parameters</p>', unsafe_allow_html=True)

    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.05,
                            help="Higher = more creative, lower = more deterministic")
    max_tokens = st.slider("Max tokens", 128, 4096, 1024, 128)

    st.markdown("---")
    if st.button("🗑  Clear history", use_container_width=True):
        st.session_state.history = []
        st.rerun()

    st.markdown(f"""
    <div style="margin-top:2rem; padding:0.8rem; background:#12151e;
         border-radius:8px; font-size:0.78rem; color:#718096;">
        <b style="color:#a0aec0;">Active:</b><br>
        {PROVIDERS[provider]['icon']} {provider} › {model}<br>
        🌡 Temp: {temperature} &nbsp; 📝 Max: {max_tokens}
    </div>
    """, unsafe_allow_html=True)


# ── Main area ─────────────────────────────────────────────────────────────────
st.markdown("## 🧠 LangChain Prompt Studio")
st.markdown("Build, test, and iterate on prompts across multiple LLM providers.")
st.markdown("---")

col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    st.markdown("### ✍️ Input")

    with st.expander("⚙️ System prompt (optional)", expanded=False):
        system_prompt = st.text_area(
            "System prompt",
            placeholder="You are a helpful assistant...",
            height=100,
            label_visibility="collapsed",
        )

    user_prompt = st.text_area(
        "Your prompt",
        placeholder="Type your prompt here...\n\nExample: Explain quantum entanglement in simple terms.",
        height=220,
        label_visibility="collapsed",
    )

    submitted = st.button("▶  Run prompt", type="primary", use_container_width=True)


with col_right:
    st.markdown("### 💬 Response")

    response_placeholder = st.empty()

    if submitted:
        if not user_prompt.strip():
            response_placeholder.warning("Please enter a prompt first.")
        else:
            with st.spinner(f"Calling {provider} › {model}..."):
                try:
                    llm = get_llm(provider, model, temperature, max_tokens)
                    messages = []
                    if system_prompt.strip():
                        messages.append(SystemMessage(content=system_prompt.strip()))
                    messages.append(HumanMessage(content=user_prompt.strip()))

                    response = llm.invoke(messages)
                    answer = response.content

                    # store in history
                    st.session_state.history.append({
                        "provider": provider,
                        "model": model,
                        "system": system_prompt.strip(),
                        "prompt": user_prompt.strip(),
                        "response": answer,
                    })

                    response_placeholder.markdown(
                        f'<div class="response-box">{html.escape(str(answer))}</div>',
                        unsafe_allow_html=True,
                    )

                    usage = getattr(response, "usage_metadata", None)
                    if usage:
                        st.markdown(
                            f'<span class="badge">🔢 Input: {usage.get("input_tokens","—")}</span>'
                            f'<span class="badge">🔢 Output: {usage.get("output_tokens","—")}</span>',
                            unsafe_allow_html=True,
                        )

                except Exception as e:
                    response_placeholder.error(f"**Error:** {e}")

    elif st.session_state.history:
        last = st.session_state.history[-1]
        response_placeholder.markdown(
            f'<div class="response-box">{html.escape(str(last["response"]))}</div>',
            unsafe_allow_html=True,
        )


# ── History ───────────────────────────────────────────────────────────────────
if st.session_state.history:
    st.markdown("---")
    st.markdown("### 📜 Session History")

    for i, entry in enumerate(reversed(st.session_state.history)):
        idx = len(st.session_state.history) - i
        with st.expander(f"#{idx} — {entry['provider']} › {entry['model']}  |  {entry['prompt'][:60]}..."):
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**Prompt**")
                if entry["system"]:
                    st.caption(f"System: {entry['system']}")
                st.info(entry["prompt"])
            with c2:
                st.markdown("**Response**")
                st.success(entry["response"])
