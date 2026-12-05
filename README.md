# AI Campaign Strategist

A Streamlit app that turns a product brief into a campaign strategy and evaluates campaign results.

## Features
- Audience segmentation with needs, motivations, barriers and messaging
- Positioning, message pillars and three creative campaign concepts
- Channel strategy across awareness, consideration and conversion
- Budget allocation in percentages and rupees
- Week-by-week campaign calendar
- KPI, tracking and A/B testing framework
- Campaign evaluation: CTR, CPC, CPA and ROAS calculations
- AI diagnosis, optimisation experiments and a two-week action plan

## Deploy online (no local installation)
1. Create a GitHub repository.
2. Upload `app.py`, `requirements.txt`, `README.md`, and `.env.example`.
3. Visit https://share.streamlit.io/ and sign in with GitHub.
4. Create an app; select your repository, `main` branch and `app.py`.
5. In Advanced settings → Secrets, add:
   `OPENAI_API_KEY = "your_api_key"`
6. Deploy.

Get an API key at https://platform.openai.com/api-keys.
API usage is billed separately from a ChatGPT subscription. Never upload API keys to GitHub.

## Important limitations
Audience segments and campaign concepts are hypotheses unless validated with research.
Channel costs are planning estimates, not live media-buying quotes.
ROAS is revenue divided by ad spend; it is not profit or proof of incrementality.
