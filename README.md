# Trading Game Series

A five-session educational finance simulation covering portfolio decisions, option payoffs and Greeks, variance estimation, crisis risk, and tournament-style risk management.

> Educational simulation only. No real capital, live trading, or historical performance claims.

## Verified supporting demos

The first three sessions now link to installable, tested repositories with deterministic result artifacts:

1. [mm-simulator](https://github.com/JoshGutierrez56/mm-simulator) — card-based portfolio allocation and realized P&L accounting; [results](https://github.com/JoshGutierrez56/mm-simulator/tree/agent/repository-repair/results).
2. [greeks-payoffs](https://github.com/JoshGutierrez56/greeks-payoffs) — exact discrete option pricing, finite-difference Greeks, and a Black-Scholes analog; [results](https://github.com/JoshGutierrez56/greeks-payoffs/tree/agent/repository-repair/results).
3. [variance-dispersion](https://github.com/JoshGutierrez56/variance-dispersion) — variance quote updates and deterministic settlement; [results](https://github.com/JoshGutierrez56/variance-dispersion/tree/agent/repository-repair/results).

The result links above point to the repair branches until those changes are merged into each repository’s default branch.

## Sessions

- **Session 1 — Portfolio card simulation:** choose opportunities, manage exposure and cash, and explain realized P&L.
- **Session 2 — Options payoff and Greeks:** price a discrete card-sum option and observe delta, gamma, resolution sensitivity, and support-width sensitivity.
- **Session 3 — Variance estimation:** quote variance as community cards reveal information and compare estimates with the invariant realized variance.
- **Session 4 — Crisis regime:** apply liquidity shocks, widening spreads, correlation changes, drawdown limits, and cash constraints.
- **Session 5 — Final tournament:** combine risk budgets, regime adaptation, scoring discipline, and a final investment rationale.

## Run the demos

Each source repository uses the same pattern:

```bash
git clone https://github.com/JoshGutierrez56/mm-simulator.git
cd mm-simulator
git switch agent/repository-repair
pip install -r requirements.txt
pip install -e .
pytest -q
python scripts/run_demo.py
```

Replace `mm-simulator` in the clone and `cd` commands with `greeks-payoffs` or `variance-dispersion` for Sessions 2 and 3. The demos require no credentials or live data.

## Preview assets

![Strategy guide preview](assets/screenshots/trading-game-strategy-guide-preview.png)

![Printable card sheet](assets/screenshots/trading-game-card-sheet-preview.png)

![Leaderboard preview](assets/screenshots/trading-game-leaderboard-preview.png)

Additional simulated screenshots are documented in [`assets/screenshots/README.md`](assets/screenshots/README.md).

## Project materials

- [`docs/project-overview.md`](docs/project-overview.md)
- [`docs/session-guide.md`](docs/session-guide.md)
- [`docs/safety-disclaimer.md`](docs/safety-disclaimer.md)
- [`docs/repo-map.md`](docs/repo-map.md)
- [`docs/demo-plan.md`](docs/demo-plan.md)

## Real-data upgrade assessment

**Status: real data does not belong in this landing repository.**

This project is the classroom curriculum and navigation layer. Keep its demonstrations credential-free and deterministic. Any WRDS, licensed-news, or options research should live in the underlying source repositories with their own provider gates, tests, evidence boundaries, and result artifacts.

An instructor may later use delayed, anonymized, or aggregate market snapshots as teaching prompts, subject to provider terms. Those snapshots must not be presented as executable trading results, and restricted provider data must not be committed here.

The underlying `greeks-payoffs` repository now has a separate ORATS snapshot validator, while `mm-simulator` has a metadata-only WRDS TAQ entitlement gate. This landing page deliberately does not duplicate credentials, provider clients, or restricted data.

## Current boundary

Sessions 1–3 have working deterministic Python demonstrations. Sessions 4–5 are documented classroom designs and do not yet have standalone simulation engines. Screenshots, scores, returns, and risk statistics are illustrative and must not be presented as trading performance.

## License

MIT. See [`LICENSE`](LICENSE).
