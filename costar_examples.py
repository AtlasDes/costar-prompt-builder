# costar_examples.py
# A small library of vague-prompt -> CO-STAR-prompt examples,
# pulled from the AI Foundations & Prompt Engineering training material.
# Each example is used in two places in the app:
#   1. The "Browse Examples" tab, so visitors can see the framework in action.
#   2. The "find a similar example" helper, which suggests the closest match
#      to whatever situation the user types in.

EXAMPLES = [
    {
        "title": "Announcing a new shift schedule",
        "tags": ["schedule", "shift", "team", "announcement", "change management"],
        "vague": "Write a message to my employees about the new shift schedule.",
        "context": "I manage a 6-person support team. We are introducing a new shift schedule, and some team members may be resistant to the change.",
        "objective": "Draft a clear, professional email announcing the new schedule.",
        "style": "Clear, professional email.",
        "tone": "Empathetic but firm.",
        "audience": "Team members who will be affected by the change.",
        "response": "Under 150 words, with 3 key bullet points.",
        "negative": "Don't sound rude or dismissive of concerns.",
    },
    {
        "title": "Explaining a missed deadline to your manager",
        "tags": ["deadline", "manager", "accountability", "project", "email"],
        "vague": "Write an email to my manager about a missed deadline.",
        "context": "I'm managing a project where we missed an important deadline because a key dependency was delayed.",
        "objective": "Update my manager without sounding like I'm making excuses, and communicate the recovery plan.",
        "style": "Short, professional, direct.",
        "tone": "Accountable and solution-oriented.",
        "audience": "Senior manager who prefers direct communication.",
        "response": "Email, under 150 words.",
        "negative": "Don't make excuses. Don't bury the recovery plan.",
    },
    {
        "title": "Announcing a mandatory return-to-office policy",
        "tags": ["office", "policy", "announcement", "company-wide", "resistance"],
        "vague": "Our company is introducing a mandatory 3-day work-from-office policy. What should I communicate to employees?",
        "context": "Mandatory 3-day work-from-office policy, with expected employee resistance.",
        "objective": "Explain the change, address likely concerns, and encourage a constructive response.",
        "style": "Clear, simple, non-corporate.",
        "tone": "Empathetic and transparent.",
        "audience": "All employees.",
        "response": "Short company-wide announcement with a clear headline and 3 key takeaways.",
        "negative": "Avoid corporate jargon. Don't minimize employee concerns.",
    },
    {
        "title": "Giving feedback on declining performance",
        "tags": ["feedback", "performance", "employee", "difficult conversation"],
        "vague": "Write a message to an employee whose performance has declined.",
        "context": "An employee's performance has noticeably declined over the last couple of months, but the reason is unknown.",
        "objective": "Open a constructive conversation about the decline without assuming the cause.",
        "style": "Direct but supportive.",
        "tone": "Non-accusatory, curious rather than judgmental.",
        "audience": "The employee, one-on-one.",
        "response": "Under 120 words.",
        "negative": "Avoid sounding accusatory. Don't assume the reason for the decline. Don't use threatening language. Don't make it overly formal.",
    },
    {
        "title": "Announcing a promotion on LinkedIn",
        "tags": ["linkedin", "promotion", "social", "personal brand"],
        "vague": "Write a LinkedIn post about my promotion.",
        "context": "I was recently promoted and want to share the news professionally.",
        "objective": "Announce the promotion in a way that feels genuine, not self-congratulatory.",
        "style": "Personal, conversational LinkedIn post.",
        "tone": "Grounded and authentic, not boastful.",
        "audience": "My professional network.",
        "response": "A short LinkedIn post, a few sentences.",
        "negative": "Don't sound boastful. Don't use clichés like 'thrilled to announce' or 'exciting journey.' Don't exaggerate achievements.",
    },
    {
        "title": "Writing patient discharge instructions",
        "tags": ["healthcare", "patient", "instructions", "medical"],
        "vague": "Write patient discharge instructions for hip surgery.",
        "context": "A patient is being discharged after hip surgery and needs clear home-care instructions.",
        "objective": "Give the patient instructions they can follow safely at home.",
        "style": "Plain-language instructional format.",
        "tone": "Reassuring and clear.",
        "audience": "A patient who may be elderly or live alone.",
        "response": "Under 150 words.",
        "negative": "Avoid medical jargon. Do not suggest medication dosages. Don't assume the patient lives alone.",
    },
]


def assemble_prompt(context, objective, style, tone, audience, response, negative=""):
    """Combine the six CO-STAR fields (plus optional negative constraints)
    into one structured prompt, the way the training examples do it."""
    parts = []
    if context:
        parts.append(f"Context: {context}")
    if objective:
        parts.append(f"Objective: {objective}")
    if style:
        parts.append(f"Style: {style}")
    if tone:
        parts.append(f"Tone: {tone}")
    if audience:
        parts.append(f"Audience: {audience}")
    if response:
        parts.append(f"Response format: {response}")
    if negative:
        parts.append(f"Constraints (avoid): {negative}")
    return " ".join(parts)


def find_closest_example(user_text, examples=EXAMPLES, top_n=1):
    """Very simple keyword-overlap matcher — no AI/API call needed.
    Scores each example by how many words it shares with the user's text
    (comparing against title + tags + vague prompt) and returns the best match(es).
    Good enough to say 'here's a similar situation' without any paid service."""
    if not user_text or not user_text.strip():
        return []

    user_words = set(user_text.lower().split())
    scored = []
    for ex in examples:
        haystack = " ".join([ex["title"], ex["vague"], " ".join(ex["tags"])]).lower()
        haystack_words = set(haystack.split())
        overlap = len(user_words & haystack_words)
        if overlap > 0:
            scored.append((overlap, ex))

    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [ex for _, ex in scored[:top_n]]
