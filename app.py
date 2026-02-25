# UI
import streamlit as st
from analyzer import analyze_ticket

st.set_page_config(page_title="AI IT Support Copilot", layout="wide")

st.title("AI IT Support Copilot")
st.caption("AI ticket analysis")

# state
if "history" not in st.session_state:
    st.session_state.history = []

# sidebar
with st.sidebar:
    st.header("History")
    for item in reversed(st.session_state.history):
        with st.expander(f"{item['category']} | {item['priority']}"):
            st.write(item["ticket"])

# input form
with st.form("ticket_form"):
    ticket = st.text_area("Enter ticket", height=120)
    submit = st.form_submit_button("Analyze")

# process
if submit and ticket.strip():

    with st.spinner("Analyzing..."):
        result = analyze_ticket(ticket)

    if "error" in result:
        st.error("Analysis failed")
    else:

        # save history
        st.session_state.history.append({
            "ticket": ticket,
            "category": result["category"],
            "priority": result["priority"]
        })

        col1, col2 = st.columns(2)

        # analysis
        with col1:
            st.write("Category:", result["category"])
            st.write("Priority:", result["priority"])
            st.write("Confidence:", f"{result['confidence']}%")
            st.write("Escalation:", result["escalation_required"])

        # resolution
        with col2:
            st.write("Resolution:")
            st.write(result["suggested_resolution"])

        # response
        st.write("Response:")
        st.success(result["user_response"])