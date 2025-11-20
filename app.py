import streamlit as st
from openai import OpenAI
import os

# Page Config
st.set_page_config(page_title="AI Board of Advisors", layout="wide")

# Title and Introduction
st.title("The AI Board of Advisors")
st.markdown("""
This tool orchestrates a debate between multiple AI models to provide a comprehensive answer.
Each model acts as a specialist, and a final 'Judge' synthesizes their insights.
""")

# Sidebar for Configuration
with st.sidebar:
    st.header("Configuration")
    
    # API Key Handling
    api_key = st.text_input("OpenRouter API Key", type="password")
    if not api_key:
        # Try to get from secrets or env
        if "OPENROUTER_API_KEY" in st.secrets:
            api_key = st.secrets["OPENROUTER_API_KEY"]
        elif "OPENROUTER_API_KEY" in os.environ:
            api_key = os.environ["OPENROUTER_API_KEY"]
    
    if not api_key:
        st.warning("Please enter your OpenRouter API Key to proceed.")
        st.stop()
        
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    
    st.success("API Key loaded!")

    st.subheader("The Advisors")
    
    # Advisor 1 Config
    st.markdown("### 🧠 Advisor A: The Strategist")
    model_a = st.selectbox(
        "Model A", 
        ["anthropic/claude-3.5-sonnet", "google/gemini-pro-1.5", "openai/gpt-4o"], 
        index=0,
        key="model_a"
    )
    prompt_a = st.text_area("System Prompt A", "You are a strategic thinker. Analyze the user's request from a long-term, high-level perspective. Focus on mission alignment, leverage, and systematic thinking.", height=100)

    # Advisor 2 Config
    st.markdown("### 💡 Advisor B: The Visionary")
    model_b = st.selectbox(
        "Model B", 
        ["google/gemini-pro-1.5", "anthropic/claude-3-opus", "x-ai/grok-beta"], 
        index=0,
        key="model_b"
    )
    prompt_b = st.text_area("System Prompt B", "You are a visionary and creative thinker. Look for out-of-the-box solutions, innovative approaches, and potential opportunities that others might miss. Be optimistic and expansive.", height=100)

    # Advisor 3 Config
    st.markdown("### 🛡️ Advisor C: The Critic")
    model_c = st.selectbox(
        "Model C", 
        ["meta-llama/llama-3-70b-instruct", "mistral/mistral-large", "openai/gpt-4-turbo"], 
        index=0,
        key="model_c"
    )
    prompt_c = st.text_area("System Prompt C", "You are a critical realist. Challenge assumptions, identify risks, and point out potential failure modes. Be grounded, skeptical, and practical.", height=100)

    st.subheader("The Judge")
    judge_model = st.selectbox(
        "Judge Model",
        ["openai/gpt-4o", "anthropic/claude-3.5-sonnet", "anthropic/claude-3-opus"],
        index=0
    )
    judge_prompt = "You are a wise judge. You have heard arguments from a Strategist, a Visionary, and a Critic. Synthesize their insights into a cohesive, actionable recommendation. Give a short and coherent of the viewpoint of the Strategist, the Visionary, and the Critic, and the conflicts between them and resolve them logically."

    # Load User Profile
    try:
        with open("user_profile.md", "r") as f:
            user_profile = f.read()
    except FileNotFoundError:
        user_profile = "User profile not found."

# Main Interface
user_query = st.chat_input("What challenge are you facing today?")

if user_query:
    st.session_state.messages = [{"role": "user", "content": user_query}]
    
    # Display User Query
    with st.chat_message("user"):
        st.write(user_query)
    
    # Create columns for parallel processing display
    col1, col2, col3 = st.columns(3)
    
    responses = {}
    
    # Advisor A
    with col1:
        st.markdown(f"**{model_a.split('/')[-1]}** (Strategist)")
        with st.chat_message("assistant"):
            with st.status("Thinking...", expanded=True) as status:
                try:
                    stream_a = client.chat.completions.create(
                        model=model_a,
                        messages=[
                            {"role": "system", "content": f"{prompt_a}\n\nUser Profile:\n{user_profile}"},
                            {"role": "user", "content": user_query}
                        ],
                        stream=True
                    )
                    response_a = st.write_stream(stream_a)
                    responses["strategist"] = response_a
                    status.update(label="Complete", state="complete", expanded=True)
                except Exception as e:
                    st.error(f"Error: {e}")
                    responses["strategist"] = "Error generating response."

    # Advisor B
    with col2:
        st.markdown(f"**{model_b.split('/')[-1]}** (Visionary)")
        with st.chat_message("assistant"):
            with st.status("Thinking...", expanded=True) as status:
                try:
                    stream_b = client.chat.completions.create(
                        model=model_b,
                        messages=[
                            {"role": "system", "content": f"{prompt_b}\n\nUser Profile:\n{user_profile}"},
                            {"role": "user", "content": user_query}
                        ],
                        stream=True
                    )
                    response_b = st.write_stream(stream_b)
                    responses["visionary"] = response_b
                    status.update(label="Complete", state="complete", expanded=True)
                except Exception as e:
                    st.error(f"Error: {e}")
                    responses["visionary"] = "Error generating response."

    # Advisor C
    with col3:
        st.markdown(f"**{model_c.split('/')[-1]}** (Critic)")
        with st.chat_message("assistant"):
            with st.status("Thinking...", expanded=True) as status:
                try:
                    stream_c = client.chat.completions.create(
                        model=model_c,
                        messages=[
                            {"role": "system", "content": f"{prompt_c}\n\nUser Profile:\n{user_profile}"},
                            {"role": "user", "content": user_query}
                        ],
                        stream=True
                    )
                    response_c = st.write_stream(stream_c)
                    responses["critic"] = response_c
                    status.update(label="Complete", state="complete", expanded=True)
                except Exception as e:
                    st.error(f"Error: {e}")
                    responses["critic"] = "Error generating response."

    st.divider()
    
    # The Judge
    st.header("⚖️ The Verdict")
    with st.chat_message("assistant"):
        with st.status("Synthesizing...", expanded=True) as status:
            final_input = f"""
            User Query: {user_query}
            
            Advisor A (Strategist) said:
            {responses.get('strategist')}
            
            Advisor B (Visionary) said:
            {responses.get('visionary')}
            
            Advisor C (Critic) said:
            {responses.get('critic')}
            """
            
            try:
                stream_judge = client.chat.completions.create(
                    model=judge_model,
                    messages=[
                        {"role": "system", "content": f"{judge_prompt}\n\nUser Profile:\n{user_profile}"},
                        {"role": "user", "content": final_input}
                    ],
                    stream=True
                )
                st.write_stream(stream_judge)
                status.update(label="Verdict Reached", state="complete", expanded=True)
            except Exception as e:
                st.error(f"Error: {e}")

