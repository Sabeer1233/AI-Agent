# Aptos DeFi AI Agent 🚀

Professional AI agent for Aptos DeFi research & recommendations.

## Quick Start (Windows)
```
cd aptos-defi-agent
venv\\Scripts\\activate
pip install -r requirements.txt
copy .env.example .env  # Add OPENAI_API_KEY
```

## Backend CLI
```
python main.py --test-fetch  # Data test
python main.py  # AI rec
```

## Professional Frontend 🎨
```
streamlit run app.py
```
- Live dashboard: TVL charts, score radar, AI rec card.
- Interactive plots (Plotly), dark theme ready.
- Tabs for dashboard/CLI docs.
- Auto-refresh research.

## Features
- DefiLlama + Aptos on-chain data.
- Pandas scoring (TVL/growth).
- OpenAI GPT recs with reasons/risks.
- Cool UI: Metrics cards, bar/radar charts.

See TODO.md for more.


