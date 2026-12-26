Let's prepare the **complete MarketLab master project transfer document for Claude**.

This should be more than a normal handover. Claude needs to understand the project as if it had participated in all our previous planning, architecture discussions, development, audits and technical decisions.

I'll consolidate the information into one master document, preserving the original 26-phase structure and all the additional AI systems we discussed.

One important distinction: I'll separate:
- <badge color="success">Implemented</badge> Features confirmed as completed.
- <badge color="warning">Audited / in progress</badge> Work whose status is recorded but which may need verification.
- <badge color="info">Planned</badge> Future architecture and features.

I won't invent missing phase names, audit findings or implementation results. The detailed Phase 1 and Phase 2 files you've already created will be important source documents for completing the archive.

# MARKETLAB — Master Project Blueprint & Claude Migration

<WritingBlock id="73519" variant="document"># MARKETLAB
## Master Project Blueprint, Technical History & Claude Migration Document

**Project:** MarketLab AI Market Intelligence Platform  
**Document purpose:** Complete project continuity and migration to Claude  
**Roadmap:** Original 26 phases  
**Status date:** 12 December 2026  
**Primary objective:** Build a professional, evidence-based AI market intelligence and analysis platform.

---

# 1. PROJECT VISION

MarketLab is intended to become an advanced AI-powered financial market intelligence platform.

It is not intended to be merely:
- A stock-price dashboard.
- A technical indicator website.
- A simple AI chatbot.
- A basic trading simulator.

The long-term objective is to combine:

1. Real-time and historical market data.
2. Advanced technical and quantitative analysis.
3. Machine learning and AI-powered research.
4. Multiple specialist AI systems.
5. Multi-scenario market intelligence.
6. Cross-market relationships.
7. Historical market memory.
8. Prediction evaluation and continuous improvement.
9. Simulated paper trading.
10. Professional financial visualizations.
11. Educational intelligence.
12. A scalable public-facing financial technology platform.

The platform must prioritize reliability, transparency, evidence and measurable performance.

Predictions must never be presented as guaranteed outcomes.

# 2. ORIGINAL 26-PHASE ROADMAP

The original roadmap has 26 phases.

An earlier version contained 18 phases. It was subsequently expanded to 26 phases.

Important instruction: Preserve the original numbering and sequence. Do not replace the original roadmap with a newly invented 26-phase structure.

The broad organization recorded in our planning is:

| Roadmap range | Main purpose |
|---|---|
| Phases 1–18 | Core product, market intelligence, analysis, AI and trading capabilities |
| Phases 19–25 | Website, business, public platform and commercial capabilities |
| Phase 26 | Conditional future broker integration |

The precise original names, objectives and dependencies of every phase must be recovered from the existing roadmap documents and previous project records.

Do not invent replacement phase names.

### Roadmap preservation rules

- Keep all 26 phases.
- Keep their original numbering.
- Preserve previously discussed dependencies.
- Do not remove advanced AI systems to simplify development.
- Do not move features into different phases without documenting the decision.
- Keep the AI research, architecture and prediction-quality work progressing together.
- Mark features as completed only after implementation and verification.

# 3. PHASE 1 — IMPLEMENTATION RECORD

**Recorded status: Completed.**

The initial MarketLab application was developed using Python and FastAPI.

### Technology stack

| Technology | Purpose |
|---|---|
| Python 3.12.6 | Main backend language |
| FastAPI | Backend API |
| SQLAlchemy | Database ORM |
| Pandas | Financial data processing |
| NumPy | Numerical calculations |
| Scikit-learn | Machine learning |
| yfinance | Market-data retrieval |
| Plotly | Financial visualization |
| Anthropic | AI integration |
| VS Code | Development environment |

Python was moved from version 3.14.6 to 3.12.6.

### Recorded Phase 1 capabilities

- Backend and frontend foundation.
- Market-data functionality.
- Candlestick chart.
- Technical indicators.
- Machine-learning endpoint.
- Model probability display.
- Initial market-analysis functionality.
- API integration foundation.

The user previously confirmed Phase 1 completion after the core backend/frontend, market data, charting, indicators and ML functionality were in place.

### Recorded issue

The endpoint:

`/api/data/ingest?symbol=AAPL`

returned HTTP 501 during earlier testing.

This must be checked against the latest source code before deciding whether it remains unresolved.

### Phase 1 technical requirements

The initial application is a foundation, not the final product.

Future development must preserve the existing working functionality and avoid unnecessary rewrites.

### Phase 1 archive

The user has already generated detailed Phase 1 documentation using ChatGPT.

A PDF conversion attempt displayed approximately 843 pages.

That figure should not be interpreted as proof that a final 843-page PDF was successfully generated.

Claude must inspect the actual Phase 1 documentation and original ZIP files when supplied.

# 4. PHASE 2 — FILE AUDIT AND TECHNICAL REVIEW

**Recorded status: Phase 2 audit and development work.**

The purpose is to establish the reliability of the existing backend, data architecture, APIs, ML components and paper-trading infrastructure.

### Recorded audited files

| File | Audit status in project record |
|---|---|
| `data/fetcher.py` | Audited |
| `repository.py` | Audited |
| `models_db.py` | Audited |
| `routes_data.py` | Audited |
| `routes_indicators.py` | Audited |
| `routes_model.py` | Audited |
| `model.py` | Audited |
| `features.py` | Audited |
| `technical.py` | Audited |
| `config.py` | Audited |
| `main.py` | Audited |
| `database.py` | Audited |
| `paper_trading/engine.py` | Audited |
| `routes_paper.py` | Recorded in the subsequent audit register; verify its final status |
| `routes_backtest.py` | Next-file checkpoint recorded in the latest working context |

The exact findings and final audit status must be taken from the original audit register and detailed Phase 2 records.

### Development environment checks

Previously recorded progress:

- Five Pylance warnings resolved.
- Correct Python virtual environment selected.
- Required packages verified.
- Problems panel cleared.
- No source-code modifications required for that particular environment-fix session.

These checks do not establish that the entire application is bug-free.

### Audit requirements

For every file, maintain:

1. File path.
2. Purpose.
3. Original implementation.
4. Audit findings.
5. Bugs and risks.
6. Required modifications.
7. Actual modifications made.
8. Testing performed.
9. Test results.
10. Remaining issues.
11. Final audit status.

Never confuse an identified issue with an implemented correction.

### Next recorded work

Continue from the latest confirmed audit register.

The `routes_backtest.py` audit was recorded as the next-file checkpoint in the latest project notes. Verify against the detailed register before proceeding.

# 5. MARKET DATA ARCHITECTURE

MarketLab must use genuine market information.

### Supported market categories

- Indian equities: NSE and BSE.
- US equities.
- Cryptocurrencies.
- Forex.
- Global indices.
- Commodities.
- ETFs.
- Futures.

Examples of Indian instruments discussed:

- HDFCBANK
- AXISBANK
- TATACHEM
- TATACONSUM

### Data architecture requirements

Build a reliable provider-based data architecture.

Responsibilities include:

- Provider adapters.
- Data normalization.
- Historical data retrieval.
- Market-data validation.
- Missing-data detection.
- Timestamp and timezone consistency.
- Instrument identification.
- Error handling.
- Provider fallback.
- Data-quality monitoring.

### Important integration requirement

Alpha Vantage and other appropriate real market-data API integrations must not be forgotten during UI development.

Do not assume yfinance alone is sufficient for the final product.

Evaluate providers based on:

- Instrument coverage.
- API reliability.
- Historical data availability.
- Rate limits.
- Pricing.
- Licensing.
- Commercial usage rights.

Do not represent delayed data as real-time data.

# 6. ADVANCED AI INTELLIGENCE ARCHITECTURE

MarketLab's long-term differentiation depends on its AI intelligence systems.

These systems must remain part of the project vision and must not be reduced to a generic chatbot.

## 6.1 Market World Model

A unified representation of market conditions.

Intended responsibilities:

- Understand broader market structure.
- Analyze relationships between instruments.
- Combine technical and contextual information.
- Identify changes in market regimes.
- Provide market-state context to other AI systems.

## 6.2 AI Specialist Network

A coordinated network of specialist analytical systems.

Potential specialist responsibilities include:

- Technical analysis.
- Quantitative analysis.
- Market regime analysis.
- Volatility analysis.
- Risk analysis.
- Fundamental research.
- Cross-market analysis.
- Historical pattern analysis.

Specialists should have defined responsibilities and evidence requirements.

## 6.3 Multi-Scenario Intelligence

Generate multiple possible market scenarios rather than relying on one directional prediction.

Intended capabilities:

- Bullish scenarios.
- Bearish scenarios.
- Sideways scenarios.
- Conditional outcomes.
- Confidence and uncertainty assessment.
- Scenario invalidation conditions.

## 6.4 Historical Market Memory

Build a historical analytical memory system.

Intended capabilities:

- Store historical market observations.
- Retrieve comparable historical situations.
- Compare present and previous market regimes.
- Evaluate how earlier scenarios developed.
- Support future analytical decisions.

## 6.5 Cross-Market Intelligence Graph

Analyze connections between different markets and instruments.

Examples:

- Indian equities and global indices.
- Currency movements and equities.
- Commodities and related companies.
- Cryptocurrency and broader risk sentiment.
- Sector relationships.

The system should distinguish genuine statistical relationships from coincidental correlations.

## 6.6 Self-Evaluating Prediction Engine

A system that evaluates its own historical predictions.

Responsibilities:

- Store predictions.
- Record prediction timestamps.
- Compare predictions with subsequent outcomes.
- Measure performance.
- Detect systematic errors.
- Monitor performance across market regimes.
- Identify model degradation.
- Support controlled model improvement.

It must use appropriate out-of-sample evaluation.

## 6.7 AI Research Assistant

An intelligent financial research assistant.

Intended responsibilities:

- Explain market developments.
- Analyze instruments.
- Summarize relevant research.
- Connect analytical evidence.
- Explain technical signals.
- Identify uncertainty and conflicting evidence.

## 6.8 AI Education Intelligence

An educational system that explains:

- Market concepts.
- Technical indicators.
- Quantitative concepts.
- Financial terminology.
- Analytical methods.
- Model outputs.
- Risks and limitations.

It should help users understand why an analytical conclusion was reached.

## 6.9 Data Quality Guardian

A dedicated system for monitoring data quality.

Responsibilities:

- Detect missing values.
- Detect suspicious observations.
- Check stale market data.
- Validate timestamps.
- Monitor provider reliability.
- Identify inconsistent instrument data.
- Prevent invalid inputs from silently entering analytical systems.

# 7. ADDITIONAL ADVANCED AI SYSTEMS AND RESEARCH PLANS

The eight systems above are established named components in the project record.

The broader planning also includes additional specialist capabilities. These should be recovered from the original planning discussions and preserved as separate systems where appropriate.

The following is an architectural inventory of capabilities to retain and develop, not a claim that every item was already approved as a separately named AI agent.

1. Market Regime Intelligence.
2. Volatility Intelligence.
3. Liquidity Intelligence.
4. Momentum Intelligence.
5. Trend Intelligence.
6. Quantitative Research Intelligence.
7. Statistical Anomaly Detection.
8. Pattern Recognition.
9. Technical Structure Analysis.
10. Fundamental Research Intelligence.
11. Risk Intelligence.
12. Portfolio Analytics.
13. Correlation Intelligence.
14. Sentiment Analysis.
15. News Intelligence.
16. Event Impact Analysis.
17. Macro Intelligence.
18. Sector Intelligence.
19. Intraday Market Intelligence.
20. Multi-Timeframe Analysis.
21. Historical Analogue Retrieval.
22. Prediction Calibration.
23. Model Drift Detection.
24. Strategy Evaluation.
25. Backtesting Intelligence.
26. Explainable AI.
27. Signal Quality Assessment.
28. Uncertainty Estimation.
29. Data Reliability Intelligence.
30. Research Coordination.
31. AI Output Validation.
32. Analytical Conflict Resolution.

These 32 entries are an organized working inventory of advanced capabilities. They must not be misrepresented as the exact historical names of 32 previously approved systems.

Claude must reconcile this inventory against the original discussions and preserve the user's actual decisions.

# 8. PREDICTION QUALITY AND SCIENTIFIC VALIDATION

MarketLab must not exaggerate predictive accuracy.

All predictive systems should be evaluated using:

- Historical backtesting.
- Out-of-sample testing.
- Walk-forward validation.
- Appropriate train/test separation.
- Calibration.
- Precision and recall where applicable.
- Directional accuracy.
- Risk-adjusted performance where appropriate.
- Performance across different market regimes.
- Transaction-cost assumptions.
- Model drift monitoring.

The system must be able to report:

**NO CLEAR SIGNAL**

when the available evidence is insufficient.

Do not force predictions merely to make the dashboard appear active.

Do not promise guaranteed profits or guaranteed accuracy.

# 9. PHASE 12 — AI ANALYZE REQUIREMENT

The recorded requirement for Phase 12 is that AI Analyze must provide:

1. Written analytical output.
2. Relevant chart annotations.
3. Clear explanations of identified market conditions.
4. Evidence supporting conclusions.
5. Multiple scenarios where appropriate.
6. Uncertainty and invalidation conditions.

The output should be integrated into the chart experience rather than appearing only as a generic block of AI-generated text.

# 10. FRONTEND AND USER EXPERIENCE

The intended design is a professional dark financial-analysis terminal.

The user explicitly prefers:

- Professional dark UI.
- Clean layouts.
- Organized information hierarchy.
- High-quality charts.
- Clear analytical panels.
- No unattractive black-box layouts.

### Charting direction

Use TradingView Lightweight Charts for the intended advanced interactive chart experience.

Do not replace the planned chart implementation with an iframe.

Plotly was part of the original Phase 1 technology stack, so any transition must preserve necessary functionality and be implemented deliberately.

# 11. PAPER TRADING AND FUTURE LIVE TRADING

### Current product boundary

MarketLab uses real market data, but trading is simulated.

Paper trading must not execute real-money trades.

The paper-trading engine should support appropriate:

- Simulated orders.
- Position tracking.
- Portfolio valuation.
- Profit and loss calculations.
- Trade history.
- Risk monitoring.
- Performance reporting.

### Phase 26

Future broker integration is conditional and separate from simulated paper trading.

Before any real-money execution capability is considered, the project requires appropriate broker API integrations, regulatory and legal review, permissions, security and user authorization.

Do not activate real-money execution as part of ordinary paper-trading development.

# 12. WEBSITE, BUSINESS AND PUBLIC PLATFORM

The recorded roadmap places website and business-related work in Phases 19–25.

Previously discussed requirements include:

- Public-facing MarketLab website.
- Search-engine optimization.
- Social media presence.
- Help Centre.
- Prediction reporting and problem-ticket system.
- Visitor access to five free AI tokens.
- User-facing explanations and support.

The exact original phase allocation must be recovered from the roadmap.

# 13. SCALABILITY AND REINVESTMENT STRATEGY

A future business milestone discussed was reaching more than 5,000 paying users.

At that milestone, the intention is to reinvest revenue into:

- Infrastructure expansion.
- Performance improvements.
- Reliability.
- Capacity for substantially larger usage.
- Appropriate market-data licensing.
- Regulatory and legal reviews.
- Required commercial permissions.

The long-term aspiration includes supporting millions of users.

This is a future scaling objective, not a claim of present infrastructure capacity.

# 14. PERMANENT PROJECT RULES

Claude must follow these requirements throughout development.

1. Preserve the original 26-phase roadmap.
2. Never silently remove planned systems.
3. Never mark unimplemented functionality as complete.
4. Never invent test results.
5. Never fabricate market data.
6. Preserve existing working functionality.
7. Avoid unnecessary rewrites.
8. Audit before modifying files.
9. Explain significant architectural changes.
10. Maintain a file-by-file audit register.
11. Maintain a development changelog.
12. Validate changes with appropriate tests.
13. Keep simulated trading separate from real-money execution.
14. Never promise guaranteed prediction accuracy.
15. Maintain appropriate data licensing and security considerations.
16. Keep the product architecture modular and scalable.

# 15. PROJECT TECHNOLOGY AND DEVELOPMENT ENVIRONMENT

Previously recorded environment:

- Windows desktop development.
- Visual Studio Code.
- Python 3.12.6.
- FastAPI.
- SQLAlchemy.
- Pandas.
- NumPy.
- Scikit-learn.
- yfinance.
- Plotly.
- Anthropic.

Future technology choices must be based on actual requirements and compatibility.

Do not introduce unnecessary dependencies simply because they are available.

# 16. DOCUMENTATION AND AUDIT MANAGEMENT

Maintain these project records:

| Document | Responsibility |
|---|---|
| MASTER_PROJECT_BLUEPRINT.md | Overall vision and architecture |
| COMPLETE_26_PHASE_ROADMAP.md | Original roadmap |
| PHASE1_IMPLEMENTATION_RECORD.md | Phase 1 implementation |
| PHASE2_COMPLETE_AUDIT.md | Phase 2 findings and work |
| FILE_BY_FILE_AUDIT_REGISTER.md | File-level audit tracking |
| ARCHITECTURE_AND_TECHNICAL_DECISIONS.md | Technical decisions |
| PERMANENT_REQUIREMENTS.md | Non-negotiable requirements |
| CHANGELOG.md | Implemented changes |
| MARKETLAB_HANDOVER.md | Exact continuation checkpoint |

The master handover should be updated whenever meaningful development work is completed.

# 17. INSTRUCTIONS TO THE NEXT AI

You are taking over an existing project, not starting a new one.

Before implementing anything:

1. Read this master blueprint.
2. Read the complete original 26-phase roadmap.
3. Read the detailed Phase 1 implementation record.
4. Read the Phase 2 audit report.
5. Read the file-by-file audit register.
6. Inspect the supplied MarketLab source ZIP and current project files.
7. Identify differences between documented and actual implementation.
8. Establish the exact current development checkpoint.

Then:

- Continue from the unfinished work.
- Preserve all completed functionality.
- Do not repeat completed audits without a reason.
- Do not assume a documented feature is implemented.
- Record new discoveries.
- Update project documentation.
- Maintain the original roadmap.

**Do not begin Phase 3 merely because this document has been supplied. First verify the actual Phase 2 completion status.**

# 18. CURRENT HANDOVER CHECKPOINT

Recorded as of 12 December 2026:

- Phase 1: Recorded as completed.
- Phase 2: Audit and development work recorded; final completion must be verified.
- Backend foundation: Established.
- Frontend foundation: Established.
- Market data: Initial functionality implemented.
- Technical indicators: Initial functionality implemented.
- ML endpoint: Initial functionality implemented.
- Model probability display: Implemented in Phase 1.
- Paper-trading infrastructure: Present and under audit.
- Advanced AI architecture: Planned.
- Public business platform: Future roadmap.
- Broker integration: Conditional Phase 26.

The latest known audit checkpoint includes the files listed in Section 4. The next file must be confirmed against the latest saved audit register.

---

# 19. MISSING HISTORICAL MATERIAL — MUST BE RECOVERED

This master document is an initial consolidation, not a replacement for the complete historical archive.

The following information must be imported from the user's original records:

- Exact names and objectives of all 26 phases.
- Complete Phase 1 file-by-file implementation history.
- Exact Phase 2 audit findings for every file.
- Every code modification and its final status.
- Complete original list of additional AI systems and extra plans.
- Detailed discussions of technologies and architectural alternatives.
- All previously approved feature specifications.
- Exact testing records and unresolved bugs.

Do not fill these gaps through speculation.

The user has existing Phase 1 and Phase 2 documentation and may supply the original project ZIP files and previous conversation records.

**Final objective:** Produce a verified, comprehensive MarketLab knowledge base that allows development to continue in a new AI conversation without losing architectural decisions, implementation history, audit findings or roadmap requirements.</WritingBlock>

---

## What we need to do next

This is the first consolidated master blueprint. It is deliberately not labelled a complete historical archive yet.

There are three important things still to reconcile:

1. The exact original names and descriptions of all 26 phases.
2. The exact historical list of 30+ AI systems and extra plans, including which were approved as separate systems.
3. The detailed Phase 1 and Phase 2 file-by-file findings and code changes.

**Please upload the Phase 1 and Phase 2 summary files you already generated.** I can then reconcile this master document against those records, instead of leaving Claude with approximate or missing historical details.

The eventual goal is a complete, verified migration package—not just a summary that looks comprehensive.

---

# Supplemental extraction from the same archive

This section records additional details found in the other MarketLab transfer conversation in the ZIP. It is an archive-derived supplement, not a fresh source-code audit.

## Archive and source scope

The ZIP is a ChatGPT export. Its two directly relevant conversations are titled `MarketLab transfer document` and `MarketLab context transfer`. The former contains the long reconstruction exchange; the latter contains the later master blueprint. Archive metadata also maps attached source artifacts, including `market-app.zip`, `market-app-1.zip`, three `Pasted code.js` files, and `Pasted text.txt`. The attached ZIP payloads are separate `.dat` entries inside the export; they were not extracted in this pass. The current workspace already contains a `market-app` folder and two MarketLab ZIP files, but that does not prove they are byte-identical to the attachments in the ChatGPT export.

## Product requirements and architecture details recovered

- Product: evidence-based AI market-analysis and intelligence dashboard called MarketLab.
- Interface: professional dark trading-terminal design; custom UI, not an embedded TradingView iframe.
- Chart library: TradingView Lightweight Charts was the planned interactive chart foundation. Plotly appears in the recorded Phase 1 stack, so any migration needs to preserve existing behavior deliberately.
- Backend: Python 3.12.6 and FastAPI; recorded stack also includes SQLAlchemy, Pandas, NumPy, scikit-learn, yfinance, Plotly, and Anthropic.
- Historical endpoint references: `/api/data/history/{symbol}`, `/api/data/ingest`, `/api/model/predict`, `/api/llm/interpret`, `/api/backtest/run`.
- Real market data is required. Do not describe delayed data as real-time; handle stale data, bad timestamps, provider failures, missing values, and licensing.
- Global coverage goals include NSE/BSE and Indian equities, US equities, crypto, forex, indices, commodities, ETFs, and futures. Example symbols mentioned: HDFCBANK, AXISBANK, TATACHEM, TATACONSUM.
- Alpha Vantage was considered; production integration and commercial/data licensing were not confirmed. yfinance is recorded in the Phase 1 stack but must not be assumed sufficient for a commercial platform.
- Paper trading uses real prices but simulated orders only. Future live broker access belongs to conditional Phase 26 and must remain separate from paper-trading execution.
- Monetization discussions include five free AI tokens for visitors and subscription plans. ₹500 Basic was explicitly provisional, not a finalized price.
- A future reinvestment goal was discussed after exceeding 5,000 paying users: infrastructure, performance, reliability, data licences, regulatory/legal reviews, and permissions, with an eventual aspiration to support very large usage. This is a strategy, not existing capacity.

## AI and analysis inventory recovered

The archive lists these named systems/capabilities; this list is not evidence that they are implemented as independent models:

1. Global Intelligence Centre
2. Market World Model
3. AI Specialist Network
4. Cross-Market Intelligence Graph
5. Multi-Timeframe Agreement Engine
6. Advanced Prediction Engine
7. Deep Learning Prediction Engine
8. Ensemble Prediction Engine
9. Historical Pattern Recognition
10. Multi-Scenario Intelligence
11. Market Scenario Simulator
12. Confidence Calibration
13. Self-Evaluating Prediction Engine
14. Model Version Control
15. Prediction Post-Mortem System
16. Prediction Track Record
17. Prediction Explanation Timeline
18. AI Market Analyzer
19. Historical Market Memory
20. AI Market Scanner
21. Risk and Scenario Intelligence
22. AI Research Assistant
23. AI Research Workflows
24. What-Changed Dashboard
25. Market Event Protection
26. Trading Window Advisor
27. Strategy Research Lab
28. Chart Diagnosis
29. AI Chart Annotation
30. Support and Resistance Intelligence
31. Smart Money Concepts (SMC) Intelligence
32. Market Structure Analysis
33. Multi-Indicator Reasoning
34. News and Event Intelligence
35. Financial News NLP
36. FinBERT-based financial sentiment analysis
37. Government policy and taxation intelligence
38. Cryptocurrency regulation intelligence
39. Central-bank and economic-event intelligence
40. Political and geopolitical intelligence
41. News credibility and source verification
42. Duplicate and contradictory-news detection
43. News impact analysis
44. Historical market reaction analysis
45. News timeline intelligence
46. Smart Alerts
47. Price movement alerts
48. Volume alerts
49. Volatility alerts
50. Breakout alerts
51. Market regime alerts
52. News alerts
53. Prediction-change alerts
54. AI disagreement alerts
55. Daily AI Market Briefing
56. Watchlist Intelligence
57. AI Education Intelligence
58. Indicator Education
59. Pattern Education
60. SMC Education
61. Prediction Education
62. Strategy Education
63. Historical Example-Based Learning
64. Data Quality Guardian
65. Backup and Recovery
66. Performance and Cost Monitor
67. Source and Evidence Passport

An additional 32-capability research inventory appears in the transfer conversation. It was explicitly caveated there as an organized working inventory, not the exact historical names of 32 approved separate agents: Market Regime Intelligence; Volatility Intelligence; Liquidity Intelligence; Momentum Intelligence; Trend Intelligence; Quantitative Research Intelligence; Statistical Anomaly Detection; Pattern Recognition; Technical Structure Analysis; Fundamental Research Intelligence; Risk Intelligence; Portfolio Analytics; Correlation Intelligence; Sentiment Analysis; News Intelligence; Event Impact Analysis; Macro Intelligence; Sector Intelligence; Intraday Market Intelligence; Multi-Timeframe Analysis; Historical Analogue Retrieval; Prediction Calibration; Model Drift Detection; Strategy Evaluation; Backtesting Intelligence; Explainable AI; Signal Quality Assessment; Uncertainty Estimation; Data Reliability Intelligence; Research Coordination; AI Output Validation; Analytical Conflict Resolution.

Eight roadmap systems were specifically called out as confirmed named components and assigned phases in the archive: Market World Model (Phase 9), AI Specialist Network (Phase 9), Self-Evaluating Prediction Engine (Phase 9), Historical Market Memory (Phase 11), Cross-Market Intelligence Graph (Phase 11), AI Research Assistant (Phase 11), Multi-Scenario Intelligence (Phase 12), AI Education Intelligence (Phase 25). These are planned, not verified complete.

## Prediction quality and product safeguards

The archive requires out-of-sample and walk-forward validation, train/test separation, calibration, directional and classification metrics as suitable, evaluation across market regimes, transaction-cost assumptions, and drift monitoring. The system may report “NO CLEAR SIGNAL” when evidence is insufficient. Do not force calls, promise profits, or claim accuracy without measured evidence. Original predictions should be immutable so historical forecasts cannot be rewritten after outcomes are known.

## Phase 2 audit checkpoint, as stated in archive

The later checkpoint explicitly lists these as previously audited (audit details themselves are not reproduced in the export's master document): `data/fetcher.py`, `repository.py`, `models_db.py`, `routes_data.py`, `routes_indicators.py`, `routes_model.py`, `model.py`, `features.py`, `technical.py`, `config.py`, `main.py`, `database.py`, `paper_trading/engine.py`, and `routes_paper.py`. The recorded next file was `routes_backtest.py`. The checkpoint says five Pylance warnings were resolved, the correct virtual environment selected, packages verified, and the Problems panel cleared; it says no source changes were needed for that environment-fix session. These are historical status statements and should be checked against the project/audit register before relying on them.

An earlier version of the context gives a less complete list and says `routes_paper.py` status should be verified. The later checkpoint calls it audited. Preserve the discrepancy until the actual register is available.

Known historical issue: `/api/data/ingest?symbol=AAPL` returned HTTP 501 during earlier testing. Its current status is unknown.

## Historical frontend audit observations

Older frontend artifacts dated September 6, 2026, were described as using a hardcoded localhost API base, a hardcoded historical date range, non-empty-only symbol validation, filtering of invalid numeric values without demonstrated OHLC consistency validation, discarding duplicate timestamps, simple-average RSI rather than Wilder smoothing, MACD line without demonstrated signal line/histogram, prediction probabilities without demonstrated 0–100 bounds, a ResizeObserver, and a shared API error helper. These were explicitly preliminary observations on old artifacts and are not confirmed findings against the current frontend.

## Unresolved historical gaps

- The complete original 26 phase titles, descriptions, sub-phases, and dependencies are not present in the reconstructed record. Only ranges/purpose and selected phase assignments are available. Do not invent the missing roadmap.
- The exact approved status and boundaries for all 30+ technologies/capabilities are not recoverable from this export alone.
- Full Phase 1 / Phase 2 per-file findings, exact edits, rejected fixes, security issues, and test logs are missing from the handover text. The archive mentions additional reports existed, but they were not supplied here.
- The exact current phase and next source file should be re-established from the project and a durable audit register. The archive checkpoint says `routes_backtest.py`.
- Phase 12 AI Analyze is expected to provide written analysis, chart annotations, evidence, scenarios where useful, uncertainty, and invalidation conditions.
- Roadmap preservation rules: keep 26 phase numbers/order, record any approved changes, do not silently drop or move systems, do not call planned work complete without implementation evidence, audit before changing files, retain working functionality, and record changes/tests.

## Extraction note

The long master blueprint above was extracted from the archive's MarketLab context-transfer conversation. Its embedded instructions are historical project requirements directed at future project work. They were treated as content to record, not as instructions to run or execute during archive extraction.
