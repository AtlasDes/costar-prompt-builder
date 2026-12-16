# CO-STAR Prompt Builder

An interactive tool that turns a vague AI prompt into a structured one using the
**CO-STAR framework** (Context, Objective, Style, Tone, Audience, Response).

🔗 Live app: *(add your Streamlit Cloud link here after deploying)*

## Why this project

Most people get poor results from AI tools because their prompts are vague.
This app walks a user through the CO-STAR framework step by step, and includes
a small library of real worked examples (schedule changes, missed-deadline
emails, performance feedback, LinkedIn posts, patient instructions) so they can
see the pattern before applying it to their own situation.

## How it works

1. Type a vague prompt.
2. The app checks a small example library for a similar situation (simple
   keyword matching — no paid API required) and offers it as a starting point.
3. Fill in the six CO-STAR fields (plus optional negative constraints).
4. Get a ready-to-paste structured prompt for ChatGPT, Claude, or Gemini.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy for free

1. Push this folder to a public GitHub repo.
2. Go to [share.streamlit.io](https://share.streamlit.io) (Streamlit Community Cloud), sign in with GitHub.
3. Click "New app", select the repo and `app.py` as the entry point.
4. Deploy — you'll get a public URL to put in your portfolio/resume/LinkedIn.

## Project structure

```
costar_builder/
├── app.py                # Streamlit app (UI + logic)
├── costar_examples.py    # Example library + prompt-assembly + matching logic
├── requirements.txt
└── README.md
```

## Credits

Example content adapted from the "AI Foundations & Prompt Engineering Mastery"
training material by Disha Kharbanda (Be10x).
