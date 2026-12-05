import os
from datetime import datetime
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
st.set_page_config(page_title="AI Campaign Strategist", page_icon="🎯", layout="wide")
st.title("🎯 AI Campaign Strategist")
st.caption("Plan campaigns, understand audiences, allocate budgets and evaluate results.")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("OpenAI API key", value=os.getenv("OPENAI_API_KEY", ""), type="password")
    model = st.selectbox("AI model", ["gpt-4.1-mini", "gpt-4.1", "gpt-4o-mini"])

plan_tab, eval_tab = st.tabs(["🧠 Build a campaign", "📈 Evaluate performance"])

with plan_tab:
    st.subheader("Campaign brief")
    a, b = st.columns(2)
    with a:
        brand = st.text_input("Brand / company", placeholder="e.g. A new Indian skincare brand")
        product = st.text_input("Product / service", placeholder="e.g. Lightweight daily sunscreen")
        market = st.text_input("Market and geography", "India")
        audience = st.text_area("Known audience / customer insight (optional)")
        differentiator = st.text_area("Main product benefit / differentiator")
    with b:
        objective = st.selectbox("Campaign objective", ["Brand awareness", "Product launch", "Lead generation", "Conversions / sales", "App installs", "Customer retention"])
        budget = st.number_input("Total budget (₹)", min_value=1000, value=500000, step=10000)
        duration = st.selectbox("Duration", ["2 weeks", "1 month", "6 weeks", "2 months", "3 months"])
        voice = st.selectbox("Brand voice", ["Confident and clear", "Playful and relatable", "Premium and aspirational", "Trustworthy and informative", "Bold and disruptive"])
        constraints = st.text_area("Constraints (optional)", placeholder="e.g. No celebrity endorsements; digital-first")
    if st.button("Generate campaign strategy", type="primary", use_container_width=True):
        if not api_key:
            st.error("Add your OpenAI API key in the sidebar.")
        elif not brand.strip() or not product.strip():
            st.error("Please enter the brand and product.")
        else:
            prompt = f"""
Act as a senior marketing and product marketing strategist. Build a practical campaign plan from this brief.
Do not invent customer research, market shares, media rates, benchmarks or guaranteed outcomes.
Label assumptions and hypotheses. Budget allocations must total exactly 100% and add up to the total budget.

Brand: {brand}
Product: {product}
Market: {market}
Objective: {objective}
Total budget: ₹{budget:,.0f}
Duration: {duration}
Brand voice: {voice}
Audience hints: {audience or "Not provided"}
Differentiator: {differentiator or "Not provided"}
Constraints: {constraints or "None"}

Provide:
1. Executive campaign strategy and core proposition.
2. 3–4 audience segments with needs, motivations, barriers, message and priority. Label hypotheses.
3. Positioning statement, single-minded proposition and three message pillars.
4. Three distinct creative concepts, each with big idea, sample headline, executions and rationale.
5. Channel recommendations across awareness, consideration and conversion, explaining each role.
6. Budget table: channel, %, rupee amount, role and rationale. Percentages must total 100%.
7. Week-by-week campaign calendar.
8. KPI framework, tracking requirements and A/B testing plan. Do not invent targets.
9. Risks, assumptions and five customer research questions.
10. Recommend which concept to test first and why.
"""
            with st.spinner("Creating your campaign strategy..."):
                try:
                    client = OpenAI(api_key=api_key)
                    r = client.chat.completions.create(model=model, temperature=0.4, messages=[
                        {"role":"system","content":"You are a commercially minded marketing strategist. Be specific and transparent about assumptions."},
                        {"role":"user","content":prompt}
                    ])
                    report = r.choices[0].message.content
                    st.session_state["campaign_report"] = report
                except Exception as e:
                    st.error(f"Generation failed: {e}")
    if st.session_state.get("campaign_report"):
        st.divider()
        st.subheader("Your campaign strategy")
        st.markdown(st.session_state["campaign_report"])
        st.download_button("Download strategy (.md)", st.session_state["campaign_report"],
            file_name=f"campaign_strategy_{datetime.now():%Y%m%d_%H%M}.md", mime="text/markdown")

with eval_tab:
    st.subheader("Campaign performance inputs")
    x, y = st.columns(2)
    with x:
        name = st.text_input("Campaign name")
        spend = st.number_input("Actual spend (₹)", min_value=0.0, value=100000.0, step=5000.0)
        impressions = st.number_input("Impressions", min_value=0, value=500000, step=10000)
        clicks = st.number_input("Clicks", min_value=0, value=10000, step=500)
        conversions = st.number_input("Conversions / purchases", min_value=0, value=300, step=10)
    with y:
        revenue = st.number_input("Attributed revenue (₹)", min_value=0.0, value=250000.0, step=10000.0)
        leads = st.number_input("Leads (if relevant)", min_value=0, value=0, step=10)
        target_cpa = st.number_input("Target CPA (₹, optional; 0 if unknown)", min_value=0.0, value=0.0)
        goal = st.selectbox("Campaign goal", ["Awareness", "Traffic", "Leads", "Sales"])
        context = st.text_area("Other context (channels, audience, dates, benchmarks...)")
    if st.button("Evaluate campaign", type="primary", use_container_width=True):
        if not api_key:
            st.error("Add your OpenAI API key in the sidebar.")
        else:
            ctr = clicks / impressions * 100 if impressions else None
            cpc = spend / clicks if clicks else None
            cpa = spend / conversions if conversions else None
            roas = revenue / spend if spend else None
            metrics = {"CTR (%)": round(ctr,2) if ctr is not None else "N/A",
                       "CPC (₹)": round(cpc,2) if cpc is not None else "N/A",
                       "CPA (₹)": round(cpa,2) if cpa is not None else "N/A",
                       "ROAS (x)": round(roas,2) if roas is not None else "N/A"}
            st.write("### Calculated metrics")
            m1,m2,m3,m4 = st.columns(4)
            m1.metric("CTR", f"{metrics['CTR (%)']}%" if ctr is not None else "N/A")
            m2.metric("CPC", f"₹{metrics['CPC (₹)']}" if cpc is not None else "N/A")
            m3.metric("CPA", f"₹{metrics['CPA (₹)']}" if cpa is not None else "N/A")
            m4.metric("ROAS", f"{metrics['ROAS (x)']}x" if roas is not None else "N/A")
            prompt = f"""
Act as a rigorous performance marketing analyst. Diagnose only from supplied data.
Do not label results good/bad without relevant benchmarks. Explain attribution caveats.
Campaign: {name}; goal: {goal}; spend ₹{spend}; impressions {impressions}; clicks {clicks};
conversions {conversions}; leads {leads}; attributed revenue ₹{revenue}; target CPA ₹{target_cpa};
calculated metrics: {metrics}; context: {context}
Provide executive diagnosis, funnel analysis, what data does/does not show, potential bottleneck hypotheses,
five prioritised experiments (hypothesis, change, KPI, decision rule), additional data needed,
and a two-week action plan. Distinguish observed facts from hypotheses.
"""
            with st.spinner("Analysing campaign results..."):
                try:
                    client = OpenAI(api_key=api_key)
                    r = client.chat.completions.create(model=model, temperature=0.25, messages=[
                        {"role":"system","content":"You are a rigorous performance marketing analyst. Never invent benchmarks or infer causality without evidence."},
                        {"role":"user","content":prompt}
                    ])
                    analysis = r.choices[0].message.content
                    st.markdown("### Performance assessment")
                    st.markdown(analysis)
                    st.download_button("Download assessment (.md)", analysis,
                        file_name=f"campaign_performance_{datetime.now():%Y%m%d_%H%M}.md", mime="text/markdown")
                except Exception as e:
                    st.error(f"Evaluation failed: {e}")
