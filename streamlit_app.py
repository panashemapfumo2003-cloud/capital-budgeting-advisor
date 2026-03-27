import streamlit as st
from agent import (
    compute_payback_period,
    compute_npv,
    compute_irr,
    evaluate_payback,
    evaluate_npv,
    evaluate_irr,
    chatbot_response,
)

st.set_page_config(page_title="Capital Budgeting AI Advisor", layout="wide")

st.title("💰 Capital Budgeting AI Advisor")
st.markdown(
    "Evaluate investment projects using **Payback Period**, **NPV**, and **IRR** methods."
)

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["Payback Period", "NPV", "IRR", "Compare Methods", "Chatbot"]
)

# ============ PAYBACK PERIOD ============
with tab1:
    st.header("Payback Period Analysis")
    st.write(
        "How long it takes to recover the initial investment from annual cash flows."
    )

    col1, col2 = st.columns(2)
    with col1:
        pb_inv = st.number_input(
            "Initial Investment ($)", min_value=0.0, value=100000.0, step=1000.0
        )
    with col2:
        pb_cutoff = st.number_input(
            "Maximum Acceptable Payback (years)", min_value=0.0, value=3.0, step=0.5
        )

    st.write("**Enter Annual Cash Flows:**")
    pb_flows = []
    cols = st.columns(4)
    for i in range(8):
        col = cols[i % 4]
        with col:
            flow = st.number_input(
                f"Year {i+1} ($)", key=f"pb_year_{i}", value=0.0, step=1000.0
            )
            if flow != 0:
                pb_flows.append(flow)

    if pb_flows:
        try:
            pb_result = compute_payback_period(pb_inv, pb_flows)
            pb_decision = evaluate_payback(pb_result, pb_cutoff)

            st.divider()
            col1, col2, col3 = st.columns(3)
            with col1:
                if pb_result == float("inf"):
                    st.metric("Payback Period", "Never")
                else:
                    st.metric("Payback Period", f"{pb_result:.2f} years")
            with col2:
                st.metric("Cutoff", f"{pb_cutoff:.2f} years")
            with col3:
                st.metric(
                    "Decision",
                    pb_decision,
                    delta=None,
                    delta_color="normal",
                    help="Based on your cutoff threshold",
                )

            if pb_decision == "Accept":
                st.success(
                    f"✅ **ACCEPT** – Payback is {pb_result:.2f} years (≤ {pb_cutoff:.2f})"
                )
            else:
                st.error(
                    f"❌ **REJECT** – Payback is {pb_result:.2f} years (> {pb_cutoff:.2f})"
                )
        except Exception as e:
            st.error(f"Error: {e}")

# ============ NPV ============
with tab2:
    st.header("Net Present Value (NPV) Analysis")
    st.write(
        "Present value of future cash flows minus initial investment at a given discount rate."
    )

    col1, col2 = st.columns(2)
    with col1:
        npv_inv = st.number_input(
            "Initial Investment ($)", min_value=0.0, value=100000.0, step=1000.0, key="npv_inv"
        )
    with col2:
        npv_rate = st.slider(
            "Discount Rate (%)", min_value=0.0, max_value=50.0, value=10.0, step=0.5
        )

    st.write("**Enter Annual Cash Flows:**")
    npv_flows = []
    cols = st.columns(4)
    for i in range(8):
        col = cols[i % 4]
        with col:
            flow = st.number_input(
                f"Year {i+1} ($)", key=f"npv_year_{i}", value=0.0, step=1000.0
            )
            if flow != 0:
                npv_flows.append(flow)

    if npv_flows:
        try:
            npv_result = compute_npv(npv_inv, npv_flows, npv_rate / 100)
            npv_decision = evaluate_npv(npv_result)

            st.divider()
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("NPV", f"${npv_result:,.2f}")
            with col2:
                st.metric("Discount Rate", f"{npv_rate:.1f}%")
            with col3:
                st.metric("Decision", npv_decision)

            if npv_decision == "Accept":
                st.success(f"✅ **ACCEPT** – NPV is ${npv_result:,.2f} (≥ $0)")
            else:
                st.error(f"❌ **REJECT** – NPV is ${npv_result:,.2f} (< $0)")
        except Exception as e:
            st.error(f"Error: {e}")

# ============ IRR ============
with tab3:
    st.header("Internal Rate of Return (IRR) Analysis")
    st.write(
        "The discount rate that makes NPV = 0. Compare against your required rate of return."
    )

    col1, col2 = st.columns(2)
    with col1:
        irr_inv = st.number_input(
            "Initial Investment ($)", min_value=0.0, value=100000.0, step=1000.0, key="irr_inv"
        )
    with col2:
        irr_required = st.slider(
            "Required Rate of Return (%)", min_value=0.0, max_value=50.0, value=12.0, step=0.5
        )

    st.write("**Enter Annual Cash Flows:**")
    irr_flows = []
    cols = st.columns(4)
    for i in range(8):
        col = cols[i % 4]
        with col:
            flow = st.number_input(
                f"Year {i+1} ($)", key=f"irr_year_{i}", value=0.0, step=1000.0
            )
            if flow != 0:
                irr_flows.append(flow)

    if irr_flows:
        try:
            irr_result = compute_irr(irr_inv, irr_flows)
            irr_decision = evaluate_irr(irr_result, irr_required / 100)

            st.divider()
            col1, col2, col3 = st.columns(3)
            with col1:
                if irr_result is None:
                    st.metric("IRR", "N/A")
                else:
                    st.metric("IRR", f"{irr_result * 100:.2f}%")
            with col2:
                st.metric("Required Rate", f"{irr_required:.1f}%")
            with col3:
                st.metric("Decision", irr_decision)

            if irr_result is None:
                st.error("❌ **REJECT** – IRR could not be computed.")
            elif irr_decision == "Accept":
                st.success(
                    f"✅ **ACCEPT** – IRR is {irr_result * 100:.2f}% (≥ {irr_required:.1f}%)"
                )
            else:
                st.error(
                    f"❌ **REJECT** – IRR is {irr_result * 100:.2f}% (< {irr_required:.1f}%)"
                )
        except Exception as e:
            st.error(f"Error: {e}")

# ============ COMPARE METHODS ============
with tab4:
    st.header("Compare All Three Methods")
    st.write("Evaluate a project using all three methods simultaneously.")

    col1, col2, col3 = st.columns(3)
    with col1:
        cmp_inv = st.number_input(
            "Initial Investment ($)", min_value=0.0, value=100000.0, step=1000.0, key="cmp_inv"
        )
    with col2:
        cmp_discount = st.slider(
            "Discount Rate (%)", min_value=0.0, max_value=50.0, value=10.0, step=0.5, key="cmp_disc"
        )
    with col3:
        cmp_required = st.slider(
            "Required Rate (%)", min_value=0.0, max_value=50.0, value=12.0, step=0.5, key="cmp_req"
        )

    cmp_payback_cutoff = st.number_input(
        "Maximum Acceptable Payback (years)", min_value=0.0, value=4.0, step=0.5
    )

    st.write("**Enter Annual Cash Flows:**")
    cmp_flows = []
    cols = st.columns(4)
    for i in range(8):
        col = cols[i % 4]
        with col:
            flow = st.number_input(
                f"Year {i+1} ($)", key=f"cmp_year_{i}", value=0.0, step=1000.0
            )
            if flow != 0:
                cmp_flows.append(flow)

    if cmp_flows:
        try:
            # Compute all three
            pb = compute_payback_period(cmp_inv, cmp_flows)
            npv = compute_npv(cmp_inv, cmp_flows, cmp_discount / 100)
            irr = compute_irr(cmp_inv, cmp_flows)

            # Decisions
            pb_dec = evaluate_payback(pb, cmp_payback_cutoff)
            npv_dec = evaluate_npv(npv)
            irr_dec = evaluate_irr(irr, cmp_required / 100)

            st.divider()

            # Display results
            col1, col2, col3 = st.columns(3)

            with col1:
                st.subheader("Payback Period")
                if pb == float("inf"):
                    st.write("**Result:** Never recovers")
                else:
                    st.write(f"**Result:** {pb:.2f} years")
                st.write(f"**Cutoff:** {cmp_payback_cutoff:.2f} years")
                if pb_dec == "Accept":
                    st.success(f"✅ {pb_dec}")
                else:
                    st.error(f"❌ {pb_dec}")

            with col2:
                st.subheader("NPV")
                st.write(f"**Result:** ${npv:,.2f}")
                st.write(f"**Discount:** {cmp_discount:.1f}%")
                if npv_dec == "Accept":
                    st.success(f"✅ {npv_dec}")
                else:
                    st.error(f"❌ {npv_dec}")

            with col3:
                st.subheader("IRR")
                if irr is None:
                    st.write("**Result:** N/A")
                else:
                    st.write(f"**Result:** {irr * 100:.2f}%")
                st.write(f"**Required:** {cmp_required:.1f}%")
                if irr_dec == "Accept":
                    st.success(f"✅ {irr_dec}")
                else:
                    st.error(f"❌ {irr_dec}")

            st.divider()

            # Final recommendation
            accept_count = sum(
                1
                for dec in [pb_dec, npv_dec, irr_dec]
                if dec == "Accept"
            )
            st.subheader("Overall Recommendation")
            if accept_count == 3:
                st.success(
                    f"🎯 **ACCEPT** – All three methods recommend acceptance."
                )
            elif accept_count == 2:
                st.warning(
                    f"⚠️ **MIXED SIGNALS** – {accept_count}/3 methods recommend acceptance. Review carefully."
                )
            elif accept_count == 1:
                st.warning(
                    f"⚠️ **MOSTLY REJECT** – Only {accept_count}/3 method(s) recommend acceptance."
                )
            else:
                st.error(f"❌ **REJECT** – All methods recommend rejection.")

        except Exception as e:
            st.error(f"Error: {e}")

# ============ CHATBOT ============
with tab5:
    st.header("💬 AI Chatbot Assistant")
    st.write("Ask questions about investment evaluation methods and decisions.")

    question = st.text_input(
        "Ask a question:",
        placeholder="e.g., 'What is NPV?' or 'How do I calculate IRR?' or 'help'",
    )

    if question:
        response = chatbot_response(question)
        st.info(f"**You:** {question}")
        st.success(f"**Assistant:** {response}")

    st.divider()
    st.write("**Example Questions:**")
    st.write(
        """
        - "help" – Get guidance
        - "what is NPV?" – Learn about Net Present Value
        - "how do I use payback?" – Understand payback method
        - "explain IRR" – Learn about Internal Rate of Return
        - "what is a good project?" – Get investment advice
        """
    )

# ============ FOOTER ============
st.divider()
st.markdown(
    "<div style='text-align: center; color: gray; font-size: 12px;'>"
    "Capital Budgeting AI Advisor | Powered by Streamlit"
    "</div>",
    unsafe_allow_html=True,
)
