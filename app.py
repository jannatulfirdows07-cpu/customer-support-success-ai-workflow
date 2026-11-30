import pandas as pd
import streamlit as st
from src.workflow import classify_message, estimate_sentiment, suggest_priority, review_reply, recommend_action

st.set_page_config(page_title="Customer Support AI Workflow Review", page_icon="💬", layout="wide")
st.title("Customer Support & Customer Success")
st.caption("AI-assisted workflow review | Portfolio demonstration")

uploaded = st.file_uploader("Upload a CSV with ticket_id, customer_message, agent_reply columns", type=["csv"])
df = pd.read_csv(uploaded) if uploaded else pd.read_csv("data/sample_customer_queries.csv")

required = {"customer_message", "agent_reply"}
if not required.issubset(df.columns):
    st.error("CSV must include customer_message and agent_reply columns.")
    st.stop()
if "ticket_id" not in df.columns:
    df.insert(0, "ticket_id", [f"T{i+1:03d}" for i in range(len(df))])

rows = []
for _, row in df.iterrows():
    category = classify_message(row["customer_message"])
    sentiment = estimate_sentiment(row["customer_message"])
    priority = suggest_priority(row["customer_message"], sentiment)
    reply_review = review_reply(row["agent_reply"])
    rows.append({
        "Ticket": row["ticket_id"], "Category": category, "Sentiment": sentiment,
        "Priority": priority, "Reply Quality (%)": reply_review["quality_score"],
        "Recommended Action": recommend_action(category, sentiment, priority)
    })

result = pd.DataFrame(rows)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Tickets reviewed", len(result))
c2.metric("High priority", int((result["Priority"] == "High").sum()))
c3.metric("Negative sentiment", int((result["Sentiment"] == "Negative").sum()))
c4.metric("Average reply score", f'{result["Reply Quality (%)"].mean():.0f}%' if len(result) else "N/A")

st.subheader("Ticket review")
st.dataframe(result, use_container_width=True, hide_index=True)
st.subheader("Workflow insights")
if len(result):
    st.write("**Most common category:**", result["Category"].mode().iloc[0])
    st.write("**Priority distribution**")
    st.bar_chart(result["Priority"].value_counts())
    st.write("**Suggested focus:** Review high-priority and negative-sentiment tickets first, then improve replies with a clear next step and explicit follow-up expectation.")

st.download_button("Download reviewed tickets CSV", result.to_csv(index=False).encode("utf-8"),
                   file_name="customer_support_workflow_review.csv", mime="text/csv")
st.info("Demo note: classifications and scores are transparent heuristics, not validated predictions. A human should review every recommendation.")
