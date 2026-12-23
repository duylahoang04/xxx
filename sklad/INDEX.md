# Sklad skills (23. 12. 2026)

Skills odložené pro případ potřeby. Nejsou v `.claude/skills/`, takže **se nenačítají a neberou tokeny**. Použití: `grep -i <téma> sklad/INDEX.md`,
pak přečti jen ten jeden `SKILL.md`. Cesty `skills/<název>/` uvnitř textů znamenají `sklad/<repozitář>/<název>/`. Skripty nejsou prověřené
řádek po řádku, před spuštěním je přečti. Osvědčí-li se skill, přesuň ho do `.claude/skills/`.

Vynechány jsou obrázky, testy a to, co už máme (`backtest-expert`, `trading-strategy-auditor`, `strategy-research-journal`). Úplné kopie všech
7 repozitářů a modely Kronos: `/mnt/project-files/sklad/`.

## SkillEvaluator (1)

- [skillevaluator](SkillEvaluator/skillevaluator/SKILL.md): Run and interpret SkillEvaluator for agent skills. Use for any skill benchmark or eval - validating or scoring a SKILL.md, writing evals.json test

## claude-skills (31)

- [brag](claude-skills/brag/SKILL.md): Memorialize something you just built by generating a self-contained "showcase" page for it — a persuasive, good-looking deep dive: what it is, why
- [branch](claude-skills/branch/SKILL.md): Create an isolated git worktree for a task and log it to a shared work journal, so multiple Claude Code sessions run in parallel without racing on
- [claude-code-best-practices](claude-skills/claude-code-best-practices/SKILL.md): Use when asked about Claude Code workflow, prompt caching cost, session economics, CLAUDE.md hygiene, context-window management, plan mode,
- [codex-review](claude-skills/codex-review/SKILL.md): Get a second opinion on the current change or a plan from a different model (Codex), and enforce its verdict mechanically. Codex returns a structured
- [codex](claude-skills/codex/SKILL.md): Delegate a task or question to the OpenAI Codex CLI running as an isolated subagent, then relay its answer. Use when the user invokes /codex
- [comment-refactor](claude-skills/comment-refactor/SKILL.md): Refactor the comments in AI-generated (or long-lived) code — strip the accumulation of fix-history narration, obsolete explanations, and
- [crisp](claude-skills/crisp/SKILL.md): Use this skill when the user wants shorter, more direct responses. Activate on: "crisp mode", "go crisp", "/crisp", "be brief", "less tokens", "cut
- [curate](claude-skills/curate/SKILL.md): Verify a session's or handoff's factual claims against ground truth before trusting them. Dispatches the read-only `curator` subagent to check claims
- [evaluate](claude-skills/evaluate/SKILL.md): Tear down a third-party product/tool/library from a single URL and answer two questions: (1) is the product worth adopting as-is — installed into
- [fix-issue](claude-skills/fix-issue/SKILL.md): Take a GitHub issue and actually resolve it end to end — read the issue, reproduce it, fix it in an isolated branch with a test, verify, and open a
- [frontier-spend](claude-skills/frontier-spend/SKILL.md): Use when planning how to spend scarce or expiring access to a premium frontier-tier model (usage-capped, deprecation cliff, "how should I spend my
- [gemini-review](claude-skills/gemini-review/SKILL.md): Get a second-opinion review of the current diff (or a chosen focus — architecture, security, docs, design, performance, tests) from the Gemini CLI,
- [get-reddit](claude-skills/get-reddit/SKILL.md): Fetch and summarize a specific public Reddit thread, including its post body and useful top-level comments, for idea discovery and development work.
- [github-review](claude-skills/github-review/SKILL.md): Review a GitHub pull request — the PR-review behavior that used to live in the built-in `/review`, split out now that `/review` is the review
- [handoff](claude-skills/handoff/SKILL.md): Write a rich session handoff to a pause-*.md file — checklist, decisions, files changed, self-critique, and a verbatim-id "coordinate closet" — so a
- [idea](claude-skills/idea/SKILL.md): Capture a fix / feature / research idea fast and turn it into a tracked GitHub Issue plus a lightweight planning doc, so nothing gets lost and it
- [llm-tools](claude-skills/llm-tools/SKILL.md): Use when a session is about to bulk-read 3+ files or any single file over ~400 lines, generate predictable boilerplate (tests, fixtures, config
- [mock](claude-skills/mock/SKILL.md): Quickly mock up alternative UI / interface designs as a single self-contained HTML file with a built-in view-switcher across variations, then hand it
- [persona-test](claude-skills/persona-test/SKILL.md): Run persona-based subagent tests against a target app through an app-specific adapter. Dispatches multiple parallel persona subagents — each
- [pickup](claude-skills/pickup/SKILL.md): Use when the user wants to pick up / resume the most recent handoff in an isolated worktree — finds the newest handoff doc, RESUMES the
- [review-panel](claude-skills/review-panel/SKILL.md): Run multiple independent code reviewers (Codex + Gemini + a fresh Claude) on the current diff or a plan, merge their structured verdicts, and apply a
- [review](claude-skills/review/SKILL.md): The top-level review verb — decide WHETHER, WHEN, WHICH, and HOW HARD to review a change before reaching for a review tool. Assesses the situation (a
- [session-end](claude-skills/session-end/SKILL.md): Wrap up a coding session — run a right-sized end-of-session self-critique, optionally curator-verify the claims, prepend a SESSION_LOG.md entry, and
- [session-pause](claude-skills/session-pause/SKILL.md): Write a detailed session handoff file by hand so the next session can pick up where this one left off. Use when the context window is filling up,
- [session-resume](claude-skills/session-resume/SKILL.md): Load a session handoff file and resume the work it describes. Use when the auto-resume hook doesn't apply — a new terminal, or an older handoff you
- [session-start](claude-skills/session-start/SKILL.md): Begin a documented coding session — create a per-session log so progress is tracked and later wrap-up (/session-end) has something to append to. Use
- [sitrep](claude-skills/sitrep/SKILL.md): Use when the user invokes /sitrep — an occasional "state of the union" re-orientation sweep. Verifies what has actually shipped versus what handoffs,
- [sweep](claude-skills/sweep/SKILL.md): Use when work may have been dropped between sessions — after a crash, a lockup, parallel-session churn, or on a "did we drop anything?" hunch. Crawls
- [task-observer](claude-skills/task-observer/SKILL.md): Monitors task execution for skill improvement opportunities. Use this skill during ANY multi-step task, agentic workflow, or substantive work session
- [unslop-ui](claude-skills/unslop-ui/SKILL.md): Detects and removes the visual patterns that make a website look AI-generated or "vibe-coded": the default shadcn/Tailwind look, AI-purple gradients,
- [write-post](claude-skills/write-post/SKILL.md): Turn a rough brief into a blog deep-dive draft. Takes a topic or brief, gathers the relevant sources, runs one short focused interview to pin down

## claude-trading-skills (83)

- [breadth-chart-analyst](claude-trading-skills/breadth-chart-analyst/SKILL.md): This skill should be used when analyzing market breadth charts, specifically the S&P 500 Breadth Index (200-Day MA based) and the US Stock Market
- [breakout-breadth-analyzer](claude-trading-skills/breakout-breadth-analyzer/SKILL.md) **[placené/registrace API]**: Measure how often recent US-stock 63-session high-update breakouts kept a gain five sessions later (the breakout success rate, series s5_20), pooled
- [breakout-trade-planner](claude-trading-skills/breakout-trade-planner/SKILL.md): Generate Minervini-style breakout trade plans from VCP screener output with worst-case risk calculation, portfolio heat management, and
- [canslim-screener](claude-trading-skills/canslim-screener/SKILL.md) **[placené/registrace API]**: Screen US stocks using William O'Neil's CANSLIM growth stock methodology. Use when user requests CANSLIM stock screening, growth stock analysis,
- [contrarian-setup-gate](claude-trading-skills/contrarian-setup-gate/SKILL.md): Synthesize the three Jason Shapiro contrarian-pipeline verdicts (COT crowding, news-reaction failure, weekly price-action confirmation) into one
- [cot-contrarian-detector](claude-trading-skills/cot-contrarian-detector/SKILL.md) **[placené/registrace API]**: Detect crowded speculative positioning in CFTC futures markets (COT report analysis) to find contrarian setups using Jason Shapiro's methodology.
- [cross-sectional-edge-miner](claude-trading-skills/cross-sectional-edge-miner/SKILL.md): Compare historical US equity signals with simple momentum on identical month-end universes. Use for individual-stock edge discovery, Rank IC,
- [crypto-regime-analyzer](claude-trading-skills/crypto-regime-analyzer/SKILL.md): Quantifies crypto market regime health using free, keyless public data (CoinGecko + Binance funding). Generates a 0-100 composite score across 6
- [data-quality-checker](claude-trading-skills/data-quality-checker/SKILL.md): Validate data quality in market analysis documents and blog articles before publication, and check point-in-time equity research panels before edge
- [dividend-growth-pullback-screener](claude-trading-skills/dividend-growth-pullback-screener/SKILL.md) **[placené/registrace API]**: Use this skill to find high-quality dividend growth stocks (12%+ annual dividend growth, 1.5%+ yield) that are experiencing temporary pullbacks,
- [dividend-growth-ranker](claude-trading-skills/dividend-growth-ranker/SKILL.md): Screen and rank US dividend growers using the researched G1 rules: four completed calendar years of regular dividends, at least 5% three-year DPS
- [downtrend-duration-analyzer](claude-trading-skills/downtrend-duration-analyzer/SKILL.md) **[placené/registrace API]**: Analyze historical downtrend durations and generate interactive HTML histograms showing typical correction lengths by sector and market cap.
- [drawdown-circuit-breaker](claude-trading-skills/drawdown-circuit-breaker/SKILL.md): Evaluate account-level drawdown circuit breaker rules from trader-memory-core state and decide whether new trade risk is allowed today. Uses realized
- [dual-axis-skill-reviewer](claude-trading-skills/dual-axis-skill-reviewer/SKILL.md): Review skills in any project using a dual-axis method: (1) deterministic code-based checks (structure, scripts, tests, execution safety) and (2) LLM
- [earnings-calendar](claude-trading-skills/earnings-calendar/SKILL.md) **[placené/registrace API]**: This skill retrieves upcoming earnings announcements for US stocks using the Financial Modeling Prep (FMP) API. Use this when the user requests
- [earnings-trade-analyzer](claude-trading-skills/earnings-trade-analyzer/SKILL.md) **[placené/registrace API]**: Analyze recent post-earnings stocks using a 5-factor scoring system (Gap Size, Pre-Earnings Trend, Volume Trend, MA200 Position, MA50 Position).
- [economic-calendar-fetcher](claude-trading-skills/economic-calendar-fetcher/SKILL.md) **[placené/registrace API]**: Fetch upcoming economic events and data releases using FMP API. Retrieve scheduled central bank decisions, employment reports, inflation data, GDP
- [edge-candidate-agent](claude-trading-skills/edge-candidate-agent/SKILL.md): Generate and prioritize US equity long-side edge research tickets from EOD observations, then export pipeline-ready candidate specs for
- [edge-concept-synthesizer](claude-trading-skills/edge-concept-synthesizer/SKILL.md): Abstract detector tickets and hints into reusable edge concepts with thesis, invalidation signals, and strategy playbooks before strategy
- [edge-hint-extractor](claude-trading-skills/edge-hint-extractor/SKILL.md): Extract edge hints from daily market observations and news reactions, with optional LLM ideation, and output canonical hints.yaml for downstream
- [edge-pipeline-orchestrator](claude-trading-skills/edge-pipeline-orchestrator/SKILL.md): Orchestrate the full edge research pipeline from candidate detection through strategy design, review, revision, and export. Use when coordinating
- [edge-signal-aggregator](claude-trading-skills/edge-signal-aggregator/SKILL.md): Aggregate and rank signals from multiple edge-finding skills (edge-candidate-agent, theme-detector, sector-analyst, institutional-flow-tracker) into
- [edge-strategy-designer](claude-trading-skills/edge-strategy-designer/SKILL.md): Convert abstract edge concepts into strategy draft variants and optional exportable ticket YAMLs for edge-candidate-agent export/validation.
- [edge-strategy-reviewer](claude-trading-skills/edge-strategy-reviewer/SKILL.md): Critically review strategy drafts from edge-strategy-designer for edge plausibility, overfitting risk, sample size adequacy, and execution realism.
- [event-edge-miner](claude-trading-skills/event-edge-miner/SKILL.md): Measure post-earnings drift against same-industry peers from historical release timestamps, first prints, prior consensus vintages and a checked
- [exit-manager](claude-trading-skills/exit-manager/SKILL.md): Evaluate exit rules for saved long positions without placing broker orders. Evaluates stop loss, take profit, trailing stop, timeout, regime-based
- [exposure-coach](claude-trading-skills/exposure-coach/SKILL.md) **[placené/registrace API]**: Generate a one-page Market Posture summary with net exposure ceiling, growth-vs-value bias, participation breadth, and new-entry-allowed vs
- [failed-rally-screener](claude-trading-skills/failed-rally-screener/SKILL.md) **[placené/registrace API]**: Screen US stocks and ETFs for a major run-up, a correction and a failed rebound on completed daily and weekly bars. Use for post-parabolic
- [finviz-screener](claude-trading-skills/finviz-screener/SKILL.md) **[placené/registrace API]**: Build and open FinViz screener URLs from natural language requests. Use when user wants to screen stocks or ETFs, find stocks matching criteria,
- [ftd-detector](claude-trading-skills/ftd-detector/SKILL.md) **[placené/registrace API]**: Detects Follow-Through Day (FTD) signals for market bottom confirmation using William O'Neil's methodology. Dual-index tracking (S&P 500 + NASDAQ)
- [futures-position-sizer](claude-trading-skills/futures-position-sizer/SKILL.md): Calculate contract-based futures position sizes from a direction, entry, and stop-loss, using verified per-symbol contract specs (multiplier, tick
- [fxmacrodata-calendar](claude-trading-skills/fxmacrodata-calendar/SKILL.md): Fetch official FXMacroData macro release-calendar events for trade planning, macro regime checks, and event-risk filters. Use before CPI, NFP, GDP,
- [ibd-distribution-day-monitor](claude-trading-skills/ibd-distribution-day-monitor/SKILL.md) **[placené/registrace API]**: Detect IBD-style Distribution Days for QQQ/SPY (close down at least 0.2% on higher volume), track 25-session expiration and 5% invalidation, count
- [institutional-flow-tracker](claude-trading-skills/institutional-flow-tracker/SKILL.md) **[placené/registrace API]**: Use this skill to track institutional investor ownership changes and portfolio flows using 13F filings data. Analyzes hedge funds, mutual funds, and
- [kanchi-dividend-review-monitor](claude-trading-skills/kanchi-dividend-review-monitor/SKILL.md): Monitor dividend portfolios with Kanchi-style forced-review triggers (T1-T6) and convert anomalies into OK/INSUFFICIENT_DATA/WARN/REVIEW states
- [kanchi-dividend-sop](claude-trading-skills/kanchi-dividend-sop/SKILL.md) **[placené/registrace API]**: Convert Kanchi-style dividend investing into a repeatable US-stock operating procedure. Use when users ask for かんち式配当投資, dividend screening, dividend
- [kanchi-dividend-us-tax-accounting](claude-trading-skills/kanchi-dividend-us-tax-accounting/SKILL.md): Provide US dividend tax and account-location workflow for Kanchi-style income portfolios. Use when users ask about qualified vs ordinary dividends,
- [macro-regime-detector](claude-trading-skills/macro-regime-detector/SKILL.md) **[placené/registrace API]**: Detect structural macro regime transitions (1-2 year horizon) using cross-asset ratio analysis. Analyze RSP/SPY concentration, yield curve, credit
- [manifoldbt-backtester](claude-trading-skills/manifoldbt-backtester/SKILL.md): Runs a declarative strategy spec over OHLCV bars with the manifoldbt Rust engine, pairs the fill log into round trips, and emits the eight inputs the
- [market-breadth-analyzer](claude-trading-skills/market-breadth-analyzer/SKILL.md): Quantifies market breadth health using TraderMonty's public CSV data. Generates a 0-100 composite score across 6 components (100 = healthy). No API
- [market-environment-analysis](claude-trading-skills/market-environment-analysis/SKILL.md): Comprehensive market environment analysis and reporting tool. Analyzes global markets including US, European, Asian markets, forex, commodities, and
- [market-news-analyst](claude-trading-skills/market-news-analyst/SKILL.md): This skill should be used when analyzing recent market-moving news events and their impact on equity markets and commodities. Use this skill when the
- [market-top-detector](claude-trading-skills/market-top-detector/SKILL.md) **[placené/registrace API]**: Assesses heuristic market top risk using O'Neil Distribution Days, Minervini Leading Stock Deterioration, and Monty Defensive Sector Rotation.
- [mt5-robot-tester](claude-trading-skills/mt5-robot-tester/SKILL.md): Select the best MetaTrader 5 trading robots (Expert Advisors) that have not been backtested yet, by running the MT5 Strategy Tester from the command
- [news-reaction-failure-analyzer](claude-trading-skills/news-reaction-failure-analyzer/SKILL.md) **[placené/registrace API]**: Judge whether a market FAILED to react to news favorable to a crowded speculative position — step 2 of Jason Shapiro's COT contrarian process.
- [options-strategy-advisor](claude-trading-skills/options-strategy-advisor/SKILL.md): Options trading strategy analysis and simulation tool. Provides theoretical pricing using Black-Scholes model, Greeks calculation, strategy P/L
- [pair-trade-screener](claude-trading-skills/pair-trade-screener/SKILL.md) **[placené/registrace API]**: Statistical arbitrage tool for identifying and analyzing pair trading opportunities. Detects cointegrated stock pairs within sectors, analyzes spread
- [parabolic-short-trade-planner](claude-trading-skills/parabolic-short-trade-planner/SKILL.md) **[placené/registrace API]**: Screen US equities for parabolic exhaustion patterns and generate conditional pre-market short plans, then evaluate intraday trigger fires from live
- [pead-screener](claude-trading-skills/pead-screener/SKILL.md) **[placené/registrace API]**: Screen post-earnings gap-up stocks for PEAD (Post-Earnings Announcement Drift) patterns. Analyzes weekly candle formation to detect red candle
- [portfolio-manager](claude-trading-skills/portfolio-manager/SKILL.md) **[placené/registrace API]**: Comprehensive portfolio analysis using Alpaca MCP Server integration to fetch holdings and positions, then analyze asset allocation, risk metrics,
- [position-sizer](claude-trading-skills/position-sizer/SKILL.md): Calculate risk-based position sizes for long stock trades. Use when user asks about position sizing, how many shares to buy, risk per trade, Kelly
- [pre-trade-discipline-gate](claude-trading-skills/pre-trade-discipline-gate/SKILL.md): Evaluate a local pre-trade checklist before manual order entry, blocking planless, oversized, revenge-risk, market-regime-blocked, or
- [quant-method-selector](claude-trading-skills/quant-method-selector/SKILL.md): Choose and combine statistical analysis, feature diagnostics, machine learning, and validation methods for trading edge discovery and backtest
- [relative-strength-ranker](claude-trading-skills/relative-strength-ranker/SKILL.md) **[placené/registrace API]**: Rank an explicitly defined US-stock universe by multi-period Relative Strength using actual cross-sectional percentiles and common dated, adjusted
- [scenario-analyzer](claude-trading-skills/scenario-analyzer/SKILL.md): Skill that analyzes 18-month scenarios from a news headline. Runs the primary analysis with the scenario-analyst agent and obtains a second opinion
- [sector-analyst](claude-trading-skills/sector-analyst/SKILL.md): This skill should be used when analyzing sector rotation patterns and market cycle positioning. It fetches sector uptrend data from CSV (no API key
- [signal-postmortem](claude-trading-skills/signal-postmortem/SKILL.md) **[placené/registrace API]**: Record and analyze post-trade outcomes for signals generated by edge pipeline and other skills. Track false positives, missed opportunities, and
- [skill-designer](claude-trading-skills/skill-designer/SKILL.md): Design new Claude skills from structured idea specifications. Use when the skill auto-generation pipeline needs to produce a Claude CLI prompt that
- [skill-idea-miner](claude-trading-skills/skill-idea-miner/SKILL.md): Mine Claude Code session logs for skill idea candidates. Use when running the weekly skill generation pipeline to extract, score, and backlog new
- [skill-integration-tester](claude-trading-skills/skill-integration-tester/SKILL.md): Validate multi-skill workflows defined in CLAUDE.md by checking skill existence, inter-skill data contracts (JSON schema compatibility), file naming
- [stanley-druckenmiller-investment](claude-trading-skills/stanley-druckenmiller-investment/SKILL.md): Druckenmiller Strategy Synthesizer - Integrates 8 upstream skill outputs (Market Breadth, Uptrend Analysis, Market Top, Macro Regime, FTD Detector,
- [stockbee-20pct-study](claude-trading-skills/stockbee-20pct-study/SKILL.md): Build and maintain a Stockbee-style daily 20% mover study for US equities by scanning +20%/-20% movers, classifying catalysts and setup context,
- [stockbee-episodic-pivot-analyzer](claude-trading-skills/stockbee-episodic-pivot-analyzer/SKILL.md) **[placené/registrace API]**: Analyze Stockbee-style Day 1 Episodic Pivot candidates from earnings, guidance raises, M&A, FDA/regulatory approvals, analyst actions, major
- [stockbee-exhaustion-hammer-screener](claude-trading-skills/stockbee-exhaustion-hammer-screener/SKILL.md) **[placené/registrace API]**: Screen US stocks for Stockbee-style selling-exhaustion hammer setups using prior momentum, pullback depth, undercut/reclaim, long lower-wick
- [stockbee-momentum-burst-screener](claude-trading-skills/stockbee-momentum-burst-screener/SKILL.md) **[placené/registrace API]**: Screen US stocks for Stockbee-style short-term Momentum Burst setups using 4% breakout, dollar breakout, range expansion, volume expansion, prior
- [stockbee-setup-fluency-trainer](claude-trading-skills/stockbee-setup-fluency-trainer/SKILL.md): Build a Stockbee-style setup model book from momentum-burst screener candidates, then update 3-day and 5-day forward outcomes with MFE/MAE, stop-hit
- [strategy-pivot-designer](claude-trading-skills/strategy-pivot-designer/SKILL.md): Detect backtest iteration stagnation and generate structurally different strategy pivot proposals when parameter tuning reaches a local optimum.
- [strategy-portfolio-analyzer](claude-trading-skills/strategy-portfolio-analyzer/SKILL.md): Compare explicit, fully funded, long-only allocations of one starting capital across several strategies from dated net series. Builds the base
- [technical-analyst](claude-trading-skills/technical-analyst/SKILL.md) **[placené/registrace API]**: This skill should be used when analyzing weekly price charts for stocks, stock indices, cryptocurrencies, or forex pairs. Use this skill when the
- [theme-detector](claude-trading-skills/theme-detector/SKILL.md) **[placené/registrace API]**: Detect and analyze trending market themes across sectors. Use when user asks about current market themes, trending sectors, sector rotation, thematic
- [trade-hypothesis-ideator](claude-trading-skills/trade-hypothesis-ideator/SKILL.md): Rank trading hypotheses from evidence, design a strategy from a goal, or check a research blueprint. Use trade logs, journal snippets or market
- [trade-performance-coach](claude-trading-skills/trade-performance-coach/SKILL.md): Review closed trades, partial exits, and monthly trade aggregates for process adherence, risk discipline, execution quality, and evidence-based
- [trader-memory-core](claude-trading-skills/trader-memory-core/SKILL.md) **[placené/registrace API]**: Track investment theses across their lifecycle — from screening idea to closed position with postmortem. Register theses from screener outputs,
- [trading-skills-navigator](claude-trading-skills/trading-skills-navigator/SKILL.md): Recommend the right trading workflow, skillset, API profile, and setup path from a natural-language goal. Use this as the on-ramp when a user
- [uptrend-analyzer](claude-trading-skills/uptrend-analyzer/SKILL.md): Analyzes market breadth using Monty's Uptrend Ratio Dashboard data to diagnose the current market environment. Generates a 0-100 composite score from
- [us-market-bubble-detector](claude-trading-skills/us-market-bubble-detector/SKILL.md): Evaluates market bubble risk through quantitative data-driven analysis using the revised Minsky/Kindleberger framework v2.1. Prioritizes objective
- [us-stock-analysis](claude-trading-skills/us-stock-analysis/SKILL.md): Comprehensive US stock analysis including fundamental analysis (financial metrics, business quality, valuation), technical analysis (indicators,
- [us-undervalued-growth-screener](claude-trading-skills/us-undervalued-growth-screener/SKILL.md) **[placené/registrace API]**: Autonomously screen NYSE, Nasdaq, and NYSE American operating-company stocks for undervalued-growth/GARP opportunities using forward same-basis
- [value-dividend-screener](claude-trading-skills/value-dividend-screener/SKILL.md) **[placené/registrace API]**: Screen US stocks for high-quality dividend opportunities combining value characteristics (P/E ratio under 20, P/B ratio under 2), attractive yields
- [vcp-intraday-entry](claude-trading-skills/vcp-intraday-entry/SKILL.md): Check a frozen daily VCP trade plan against completed US regular-session 5-minute bars and same-slot relative volume. Use for breakout alerts, paper
- [vcp-screener](claude-trading-skills/vcp-screener/SKILL.md) **[placené/registrace API]**: Screen S&P 500 or all US-listed stocks for Mark Minervini's Volatility Contraction Pattern (VCP), with a broader setup-candidate tier (relaxed VCP,
- [volatility-target-sizer](claude-trading-skills/volatility-target-sizer/SKILL.md): Compute a volatility-targeted holding weight and the trade quantity needed to reach it, from a user-supplied price CSV. Pure sizing arithmetic
- [weekly-performance-digest](claude-trading-skills/weekly-performance-digest/SKILL.md): Generate a weekly performance summary from closed trader-memory-core theses — win rate, expectancy, profit factor, R-multiple, MAE/MFE, and win/loss

## headroom (1)

- [headroom](headroom/headroom/SKILL.md): Use when a Python or TypeScript app sends large tool outputs, logs, JSON, search results or long chat history to an LLM and the task is to cut input

## ponytail (6)

- [ponytail-audit](ponytail/ponytail-audit/SKILL.md): Quality audit of a whole repo: bugs, security holes, what breaks under real load, risky code without tests, slow paths, and what to delete, merge or
- [ponytail-debt](ponytail/ponytail-debt/SKILL.md): List every `shortcut:` comment (and older `ponytail:` ones) as a debt ledger. One-shot report, changes nothing. Use for "ponytail debt", "what did
- [ponytail-gain](ponytail/ponytail-gain/SKILL.md): Show ponytail's measured savings (code, cost, speed) from the benchmark. One-shot display. Use for /ponytail-gain, "what does ponytail save",
- [ponytail-help](ponytail/ponytail-help/SKILL.md): Quick reference for ponytail levels, skills and commands. One-shot display. Use for /ponytail-help, "ponytail help", "how do I use ponytail".
- [ponytail-review](ponytail/ponytail-review/SKILL.md): Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fast enough, and is every line
- [ponytail-task-to-pr](ponytail/ponytail-task-to-pr/SKILL.md): Turns a task into a GitHub PR, then reviews and fixes it until nothing is left: worktree, branch, code, tests, PR, and up to 10 review rounds, each
