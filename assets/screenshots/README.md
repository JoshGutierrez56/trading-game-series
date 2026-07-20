# Screenshot Checklist

Add these screenshots before publishing. Do not add placeholder image files.

Educational simulation only. Not investment advice. No real trading performance claims.

## Required Before Publishing

1. Strategy guide deck preview
   - Open: Trading Game strategy guide deck.
   - Capture: title slide or one clean player-facing strategy slide.
   - Hide: local paths, presenter notes, unrelated windows.
   - Save as: `assets/screenshots/trading-game-strategy-guide-preview.png`.
   - README placement: opening overview or "Why This Exists".
   - Privacy risk: low.

2. Printable card sheet preview
   - Open: final printable card sheets deck.
   - Capture: one polished sheet showing game cards.
   - Hide: local paths, notes, unrelated windows.
   - Save as: `assets/screenshots/trading-game-card-sheet-preview.png`.
   - README placement: "What The Game Teaches" or "Five-Session Structure".
   - Privacy risk: low.

3. Live leaderboard workbook preview
   - Open: live leaderboard workbook.
   - Capture: master leaderboard or scoring sheet with simulated placeholder teams only.
   - Hide: real names, private club data, local paths.
   - Save as: `assets/screenshots/trading-game-leaderboard-preview.png`.
   - README placement: "What I Built" or "Screenshots".
   - Privacy risk: medium.

4. Session 1 market-making demo output
   - Repo: `mm-simulator`.
   - Run from `mm-simulator`: `python scripts/run_demo.py`.
   - Capture: clean terminal output from the deterministic simulated demo.
   - Hide: private terminal path, remotes, credentials, unrelated command history.
   - Save as: `assets/screenshots/mm-simulator-demo-output.png`.
   - README placement: "Demo Instructions".
   - Privacy risk: medium.

5. Session 2 payoff/Greeks demo output
   - Repo: `greeks-payoffs`.
   - Run from `greeks-payoffs`: `python scripts/run_demo.py`.
   - Capture: strike, revealed card, Greeks, and settlement output.
   - Hide: private terminal path and unrelated command history.
   - Save as: `assets/screenshots/greeks-payoffs-demo-output.png`.
   - README placement: "Demo Instructions".
   - Privacy risk: low.

6. Session 3 variance/dispersion demo output
   - Repo: `variance-dispersion`.
   - Run from `variance-dispersion`: `python scripts/run_demo.py`.
   - Capture: revealed cards, player estimates, and summary output.
   - Hide: private terminal path and unrelated command history.
   - Save as: `assets/screenshots/variance-dispersion-demo-output.png`.
   - README placement: "Demo Instructions".
   - Privacy risk: low.

7. Final tournament leaderboard mockup
   - Open: final tournament scoring material or live leaderboard workbook.
   - Capture: simulated final tournament standings with placeholder teams only.
   - Hide: real names, private notes, local paths.
   - Save as: `assets/screenshots/final-tournament-leaderboard-mockup.png`.
   - README placement: final tournament/session structure section.
   - Privacy risk: medium.

## Optional But Useful

- `trading-game-obsidian-index-cropped.png`: cropped master launch index preview, only if private paths and unrelated notes are hidden.
- `trading-game-project-folder-tree.png`: clean project folder tree with full parent path hidden.
- `trading-game-test-output-summary.png`: short local smoke-test output summary.
- `trading-game-readme-preview.png`: rendered README preview after real screenshots are linked.

## Minimum Viable Screenshot Set

- One deck/card visual.
- One leaderboard visual.
- One terminal demo output.
- One README project overview screenshot or diagram if available.

## Screenshot Rules

- Use simulated data only.
- Do not include credentials, tokens, private remotes, or raw Git config.
- Do not include private local paths.
- Do not show private Obsidian note contents.
- Do not show personal files, messages, live brokerage screens, or account information.
- Do not show live market data, live data credentials, or unreleased research data.
- Do not show alpha, Sharpe, returns, public adoption, or real trading performance claims.
- Use placeholder team names only.
- Keep captions educational and non-promotional.
