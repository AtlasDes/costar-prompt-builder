"""
CO-STAR Prompt Builder
----------------------
Turns a vague request into a structured CO-STAR prompt
(Context, Objective, Style, Tone, Audience, Response).

Run locally:   streamlit run app.py
Deploy free:   push this folder to GitHub, then deploy on
               https://streamlit.io/cloud (Streamlit Community Cloud).
"""

import streamlit as st
from costar_examples import EXAMPLES, assemble_prompt, find_closest_example

st.set_page_config(page_title="CO-STAR Prompt Builder", page_icon="🎯", layout="centered")

# ---------- Sidebar: what is CO-STAR ----------
with st.sidebar:
    st.header("What is CO-STAR?")
    st.markdown(
        """
A framework for turning a vague AI prompt into a structured one:

- **C**ontext — the background situation
- **O**bjective — the specific task
- **S**tyle — how it should be written
- **T**one — the emotional quality
- **A**udience — who will read it
- **R**esponse — desired format/length

Fill in each piece and the app assembles a ready-to-paste prompt
for ChatGPT, Claude, or Gemini.
        """
    )
    st.caption("Built from the AI Foundations & Prompt Engineering training material.")

st.title("🎯 CO-STAR Prompt Builder")
st.write(
    "Most AI prompts fail because they're vague. This tool walks you through "
    "the CO-STAR framework so you leave with a structured prompt you can use right away."
)

tab_build, tab_browse = st.tabs(["🛠️ Build My Prompt", "📚 Browse Examples"])

# ---------- TAB 1: Build a prompt ----------
with tab_build:
    st.subheader("1. Start with your vague prompt")
    vague = st.text_area(
        "What do you want to ask the AI, in plain words?",
        placeholder="e.g. Write a message to my employee about missing deadlines.",
        height=80,
    )

    # Suggest a similar example from the library, if we have a decent match
    if vague:
        matches = find_closest_example(vague, EXAMPLES, top_n=1)
        if matches:
            match = matches[0]
            with st.expander(f"💡 Similar situation in our examples: \"{match['title']}\" — click to use as a starting point"):
                st.write(f"**Context:** {match['context']}")
                st.write(f"**Objective:** {match['objective']}")
                st.write(f"**Style:** {match['style']}")
                st.write(f"**Tone:** {match['tone']}")
                st.write(f"**Audience:** {match['audience']}")
                st.write(f"**Response:** {match['response']}")
                if st.button("Use this as my starting point", key="use_match"):
                    st.session_state["context"] = match["context"]
                    st.session_state["objective"] = match["objective"]
                    st.session_state["style"] = match["style"]
                    st.session_state["tone"] = match["tone"]
                    st.session_state["audience"] = match["audience"]
                    st.session_state["response"] = match["response"]
                    st.session_state["negative"] = match.get("negative", "")

    st.subheader("2. Fill in the CO-STAR framework")
    col1, col2 = st.columns(2)
    with col1:
        context = st.text_area(
            "Context — background situation",
            key="context",
            placeholder="e.g. I manage a 6-person support team...",
            height=90,
        )
        objective = st.text_area(
            "Objective — the task",
            key="objective",
            placeholder="e.g. Draft an email announcing the schedule change.",
            height=90,
        )
        style = st.text_input(
            "Style — how it should read",
            key="style",
            placeholder="e.g. Clear, professional email",
        )
    with col2:
        tone = st.text_input(
            "Tone — emotional quality",
            key="tone",
            placeholder="e.g. Empathetic but firm",
        )
        audience = st.text_input(
            "Audience — who reads it",
            key="audience",
            placeholder="e.g. Team members affected by the change",
        )
        response = st.text_input(
            "Response — format / length",
            key="response",
            placeholder="e.g. Under 150 words, 3 bullet points",
        )

    negative = st.text_area(
        "Optional: Negative constraints (what to avoid)",
        key="negative",
        placeholder="e.g. Don't sound rude. Don't use corporate jargon.",
        height=70,
    )

    st.subheader("3. Generate")
    if st.button("Generate Structured Prompt", type="primary"):
        if not objective:
            st.warning("At minimum, fill in the Objective field so the AI knows the task.")
        else:
            final_prompt = assemble_prompt(context, objective, style, tone, audience, response, negative)
            st.success("Here's your structured prompt — copy it into ChatGPT, Claude, or Gemini:")
            st.code(final_prompt, language="markdown")

# ---------- TAB 2: Browse examples ----------
with tab_browse:
    st.write("See the CO-STAR framework applied to real situations from the training material.")
    for ex in EXAMPLES:
        with st.expander(ex["title"]):
            st.markdown("**Vague prompt:**")
            st.write(ex["vague"])
            st.markdown("**CO-STAR breakdown:**")
            st.write(f"- **Context:** {ex['context']}")
            st.write(f"- **Objective:** {ex['objective']}")
            st.write(f"- **Style:** {ex['style']}")
            st.write(f"- **Tone:** {ex['tone']}")
            st.write(f"- **Audience:** {ex['audience']}")
            st.write(f"- **Response:** {ex['response']}")
            if ex.get("negative"):
                st.write(f"- **Avoid:** {ex['negative']}")
            st.markdown("**Assembled structured prompt:**")
            st.code(
                assemble_prompt(
                    ex["context"], ex["objective"], ex["style"],
                    ex["tone"], ex["audience"], ex["response"], ex.get("negative", "")
                ),
                language="markdown",
            )

st.divider()
st.caption("Built as a portfolio project demonstrating the CO-STAR prompt engineering framework.")
