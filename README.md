# AI Board of Advisors

A multi-agent AI decision support system designed to help you think through complex problems by orchestrating a debate between different "personas" (Strategist, Visionary, Critic) and synthesizing their insights via a Judge.

## Features

- **Multi-Agent Debate**: Orchestrates parallel queries to multiple LLMs (via OpenRouter).
- **Diverse Perspectives**:
  - 🧠 **The Strategist**: Focuses on long-term alignment and leverage.
  - 💡 **The Visionary**: Explores creative, expansive possibilities.
  - 🛡️ **The Critic**: Identifies risks, failure modes, and practical constraints.
- **Synthesis**: A "Judge" model reviews all arguments and delivers a final verdict.
- **Customizable**: Swap out models (Claude, Gemini, GPT-4, Llama, etc.) and system prompts easily.

## Setup

1. **Clone the repository**
2. **Set up the environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate       # Bash/Zsh
   source venv/bin/activate.fish  # Fish shell
   # On Windows use: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure User Profile**:
   - Copy `user_profile_template.md` to `user_profile.md`.
   - Fill in your details. `user_profile.md` is git-ignored to protect your privacy.
4. **Run the App**:
   ```bash
   streamlit run app.py
   ```

## Usage

1. Enter your **OpenRouter API Key** in the sidebar (or set `OPENROUTER_API_KEY` in `.streamlit/secrets.toml`).
2. Select your preferred models for each advisor.
3. Type your challenge or question in the chat input.
4. Watch the agents debate and receive your synthesized advice.

## Project Structure

- `app.py`: The Streamlit application logic.
- `user_profile_template.md`: Template for your personal context (used by the agents if you paste it into the chat or extend the app to read it).
- `requirements.txt`: Python dependencies.

## Contributing

Feel free to fork and add your own agent personas or improved orchestration logic!
