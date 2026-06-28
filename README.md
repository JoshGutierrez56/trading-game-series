# Trading Game Series

The Trading Game Series is a five-session educational finance simulation that teaches market making, options, volatility, dispersion, crisis risk, and tournament-style risk management through team-based decisions and debriefs.

> Educational simulation only. Not investment advice. No real capital. No live trading. No real trading performance claims. All examples, scores, shocks, and outputs are simulated for classroom discussion and portfolio demonstration.

## Project Status

This repository is a local public-facing draft for the Trading Game Series landing page.

Current status:

- README concept insert applied.
- Supporting repository policy: landing repo first; supporting Python demo links remain `[public repo link pending]` until each repo passes final license, README, screenshot, and credential-safety review.
- Screenshots and demo assets: captured and linked in the Screenshots section below.
- License: MIT License. See `LICENSE`.
- Participant/session metrics: `[participant/session metric pending]`.
- Public publishing decision: pending.

## Why This Exists

The Trading Game Series turns advanced finance topics into playable classroom simulations for a finance or options club. Teams quote markets, choose option strategies, manage volatility and correlation views, respond to crisis shocks, and explain their decisions using a controlled educational framework with no real money or live trading.

The educational goal is to help students practice uncertainty, risk discipline, teamwork, and trade explanation. Players do not only define concepts; they choose a strategy, write down the risk, respond to a simulated shock, and explain the outcome.

## What The Game Teaches

The Trading Game teaches finance concepts by making players use them. Instead of memorizing definitions, teams make simulated decisions, respond to changing regimes, and explain what risk they took.

Core concepts include:

- Market making: bid/ask spreads, quote width, spread capture, inventory risk, and adverse selection.
- Options payoffs: calls, puts, spreads, straddles, butterflies, payoff diagrams, and defined-risk structures.
- Greeks: delta, gamma, theta, vega, and how options can win or lose for reasons beyond direction.
- Volatility: implied versus realized volatility, volatility shocks, vega exposure, and time decay.
- Variance and dispersion: index volatility, single-name volatility, correlation, and the difference between broad market movement and component movement.
- Crisis regimes: liquidity stress, bid/ask widening, correlation spikes, drawdowns, hedging, cash, and forced-selling risk.
- Risk management: risk limits, position sizing, drawdown control, shock response, and final tournament decision-making.

## Session Structure

### Session 1: Market Making Basics

- Learning goal: Understand how market makers earn spread while managing inventory, order flow, quote width, and adverse-selection risk.
- Key concepts: bid, ask, bid/ask spread, inventory, liquidity, adverse selection, risk limits.
- Player activity: Teams quote markets, accept or reject simulated flow, manage inventory, and explain the result after a shock reveal.
- Supporting artifact/repo: `mm-simulator` for market-making and portfolio-card simulation. Public link: `[public repo link pending]`.

### Session 2: Greeks and Options Payoffs

- Learning goal: Understand options as payoff shapes and risk exposures, not just directional bets.
- Key concepts: calls, puts, spreads, straddles, payoff diagrams, delta, gamma, theta, vega.
- Player activity: Teams choose option strategies, identify Greek exposures, respond to shocks, and explain why the position won or lost.
- Supporting artifact/repo: `greeks-payoffs` for option payoff, fair value, and Greeks demos. Public link: `[public repo link pending]`.

### Session 3: Variance and Dispersion Trading

- Learning goal: Understand volatility as movement and dispersion as the relationship between index movement and single-name movement.
- Key concepts: realized volatility, variance, index volatility, single-name volatility, correlation, long dispersion, short dispersion.
- Player activity: Teams choose a volatility and correlation view, respond to shock cards, and explain whether index movement, single-name movement, or correlation drove the outcome.
- Supporting artifact/repo: `variance-dispersion` for variance quotation and estimator-driven uncertainty demos. Public link: `[public repo link pending]`.

### Session 4: Crisis Regime Round

- Learning goal: Understand why crisis regimes make liquidity, drawdowns, hedges, cash, and risk limits more important.
- Key concepts: volatility shocks, liquidity freezes, bid/ask widening, correlation spikes, drawdowns, forced selling, hedging, cash.
- Player activity: Teams choose a crisis strategy, manage a shock sequence, preserve simulated capital, and explain risk-control decisions.
- Supporting artifacts: facilitator scripts, player instructions, scorecards, and live leaderboard workbook. Future crisis scenario layer: `[future extension pending]`.

### Session 5: Final Trading Tournament

- Learning goal: Combine all prior sessions into a three-round tournament that rewards simulated results, risk discipline, adaptation, and explanation quality.
- Key concepts: regime rotation, risk budget, cash, hedging, position sizing, final pitch, tournament scoring.
- Player activity: Teams choose a starting strategy, adapt after regime or shock reveals, stay inside risk limits, and give a final pitch.
- Supporting artifacts: final tournament rules, Session 5 facilitator materials, and live leaderboard workbook. Future tournament wrapper: `[future extension pending]`.

## Educational Value

The educational value of the Trading Game is that it turns finance concepts into decisions. Players do not only define Greeks, volatility, dispersion, or liquidity; they choose a strategy, write down the risk, respond to a simulated shock, and explain the outcome.

That structure reinforces a core professional habit: good trading decisions are not just directional calls. A team can be right on direction and still lose if the option was too expensive, the move was too small, the inventory was unmanaged, correlation changed, liquidity weakened, or risk limits were ignored.

The game connects theory, simulation, teamwork, and debriefing. It gives players a controlled way to practice risk language, decision discipline, and communication without real capital, live trading, or performance claims.

## Technical Build

The Trading Game Series combines educational game materials with Python-backed demos and documentation.

Current components include:

- Python demo repos for the first three sessions:
  - `mm-simulator`: market-making and portfolio-card simulation.
  - `greeks-payoffs`: options payoff, fair value, and Greeks simulation.
  - `variance-dispersion`: variance quotation and uncertainty simulation.
- Printable card decks for instruments, strategies, regimes, shocks, risk limits, and scoring adjustments.
- Strategy guide deck and player-facing session materials.
- Facilitator scripts, player instructions, debrief questions, scorecards, and print checklists.
- Live leaderboard workbook for scoring all five sessions and the final tournament.
- Obsidian documentation system for project planning, concept bridges, launch materials, and portfolio packaging.
- Future public landing repo for coordinating cleaned source repos, screenshots, demo instructions, and package documentation.

Supporting Python demos are being prepared for public release. This landing README describes the project architecture and will link to cleaned supporting repositories after final license, README, screenshot, and credential-safety review.

## Source Repositories

Supporting Python demos are being prepared for public release. This landing README describes the project architecture and educational workflow, and will link to cleaned supporting repositories after final review, licensing, screenshot capture, and credential-safety checks are complete.

- `mm-simulator`: Session 1 market-making demo. Public link: `[public repo link pending]`.
- `greeks-payoffs`: Session 2 options payoff / Greeks demo. Public link: `[public repo link pending]`.
- `variance-dispersion`: Session 3 variance / dispersion demo. Public link: `[public repo link pending]`.

Supporting repo link policy: publish or prepare this landing repo first. Do not add supporting repo links until each repo passes readiness review, including license, README QA, screenshot/demo output, credential-safety review, and a deliberate public/private decision.

Future extensions:

- Crisis regime scenario layer: `[future extension pending]`.
- Final tournament wrapper: `[future extension pending]`.
- Combined package or public landing repo decision: `[publishing path pending]`.

## Screenshots

All screenshots below are simulated educational outputs prepared for portfolio demonstration. No real capital, live data, credentials, participant names, or trading performance claims appear in any image.

### Strategy Guide Preview

![Strategy Guide Preview](assets/screenshots/trading-game-strategy-guide-preview.png)

*Facilitator-facing strategy guide preview for the five-session Trading Game Series.*

### Printable Card Sheet Preview

![Printable Card Sheet Preview](assets/screenshots/trading-game-card-sheet-preview.png)

*Printable simulated event and decision cards used for classroom gameplay.*

### Live Leaderboard Preview

![Live Leaderboard Preview](assets/screenshots/trading-game-leaderboard-preview.png)

*Educational leaderboard workbook for tracking simulated team decisions and debrief discussion.*

### Final Tournament Leaderboard Mockup

![Final Tournament Leaderboard Mockup](assets/screenshots/final-tournament-leaderboard-mockup.png)

*Optional final tournament mockup used to test end-of-series scoring and classroom flow.*

### Market-Making Demo Output

![Market-Making Demo Output](assets/screenshots/mm-simulator-demo-output.png)

*Deterministic Session 1 market-making demo output from the supporting Python materials.*

### Options Payoff / Greeks Demo Output

![Options Payoff / Greeks Demo Output](assets/screenshots/greeks-payoffs-demo-output.png)

*Deterministic Session 2 options payoff and Greeks demo output from the supporting Python materials.*

### Variance / Dispersion Demo Output

![Variance / Dispersion Demo Output](assets/screenshots/variance-dispersion-demo-output.png)

*Deterministic Session 3 variance and dispersion demo output from the supporting Python materials.*

See `assets/screenshots/README.md`.

## Demo Instructions

Demo commands will be finalized after the cleaned source repos are reviewed. Current intended demos:

```powershell
python examples/market_making_demo.py
python examples/options_payoff_demo.py
python examples/variance_dispersion_demo.py
```

Demo requirements:

- Use deterministic simulated examples.
- Require no credentials and no live data.
- Avoid private local paths in captured output.
- Avoid remotes, tokens, or raw Git configuration.
- Clearly label terminal output as simulated educational output.

See `docs/demo-plan.md` and `examples/README.md`.

## Recruiter / Interview Summary

I built the Trading Game Series as a five-session educational finance simulation for Options Club. The project demonstrates finance concepts including market making, bid/ask spreads, inventory risk, options payoffs, Greeks, implied versus realized volatility, variance, dispersion, correlation, liquidity, drawdowns, hedging, cash, and risk limits. It also demonstrates technical and project skills: Python demo repos, package cleanup planning, deterministic demos, GitHub-ready documentation, live Excel scoring, facilitator materials, printable card systems, and an Obsidian-based project workflow.

## Technical Stack

- Python
- NumPy
- pandas
- matplotlib
- SciPy
- pytest
- Jupyter notebooks
- Excel workbook for live scoring
- Obsidian for game design, facilitation materials, and project memory
- PowerPoint for printable cards and player-facing decks

## Roadmap

- Review cleanup branches and source repo commits.
- Rotate/revoke previously exposed credential before any public work.
- Choose a final license and add a top-level `LICENSE`.
- Capture required screenshots and demo outputs.
- Keep supporting repo links pending until each repo passes license, README, screenshot, credential-safety, and public/private readiness review.
- Verify demo commands still run locally.
- Add a combined crisis scenario layer.
- Add a final tournament wrapper.
- Add optional static or Streamlit demo pages.
- Add real status badges only after a public repo and CI workflow exist.

## License

Licensed under the MIT License. See `LICENSE`.

The educational simulation disclaimer still applies. The license permits reuse of the software/documentation under the MIT terms, but it does not make this project investment advice, a live trading system, or evidence of real trading performance.

## Status Badge

Status badge: `[badge pending]`.

Do not add fake badges. Add a real badge only after a public repo and CI workflow exist.

## Educational Disclaimer

This project is an educational simulation only. It is not investment advice, does not use real capital, does not run live trading, and does not claim real trading performance, alpha, Sharpe ratio, strategy returns, or portfolio returns. All examples, scores, shocks, and outputs are simulated for classroom discussion and portfolio demonstration.

## Docs

- `docs/project-overview.md`
- `docs/session-guide.md`
- `docs/safety-disclaimer.md`
- `docs/repo-map.md`
- `docs/demo-plan.md`
- `LICENSE-OPTIONS.md`
- `LICENSE-DECISION.md`

## Publishing Blockers

Before publishing:

- Rotate/revoke previously exposed credential.
- Review cleanup commits in the three source repos.
- Confirm MIT license remains the final intended license.
- Capture and review screenshots.
- Supporting repo link policy decided: landing repo first, supporting repos later.
- Do not add supporting repo links until each repo passes readiness review.
- Replace placeholder public links only when the linked repos are public, reviewed, licensed, and intended to be shared; otherwise keep placeholders.
- Run final README QA.
- Decide whether to publish this landing repo.
