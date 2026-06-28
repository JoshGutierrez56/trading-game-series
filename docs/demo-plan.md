# Demo Plan

Educational simulation only. Not investment advice. No real trading performance claims.

## Minimum Assets For First Public Version

The first public version can be simple. Required assets:

- `assets/screenshots/trading-game-strategy-guide-preview.png`
- `assets/screenshots/trading-game-card-sheet-preview.png`
- `assets/screenshots/trading-game-leaderboard-preview.png`
- `assets/screenshots/mm-simulator-demo-output.png`
- `assets/screenshots/greeks-payoffs-demo-output.png`
- `assets/screenshots/variance-dispersion-demo-output.png`
- `assets/screenshots/final-tournament-leaderboard-mockup.png`

Optional:

- cropped Obsidian project map or master launch index preview
- clean project folder tree
- short GIF of cards being selected
- short GIF of leaderboard scoring

## Command-Line Demos To Capture

Capture these after reviewing the source repo cleanup commits. Run from each repo root. Use a clean terminal and crop the prompt if it shows a private local path.

### Session 1: Market Making Basics

Repo: `mm-simulator`

Command:

```powershell
python examples/market_making_demo.py
```

Capture:

- short deterministic terminal output
- simulated educational context
- no private local paths
- no credentials, remotes, or raw Git config
- no live data

Suggested screenshot:

- `assets/screenshots/mm-simulator-demo-output.png`

Note: this demo may print simulated return and drawdown. Keep the caption clear that the output is from an educational simulation and is not real trading performance.

Optional local validation:

```powershell
python -m pytest tests/test_smoke.py -q
```

### Session 2: Greeks and Options Payoffs

Repo: `greeks-payoffs`

Command:

```powershell
python examples/options_payoff_demo.py
```

Capture:

- terminal output, payoff chart, or Greeks table
- no private local paths
- no live data

Suggested screenshot:

- `assets/screenshots/greeks-payoffs-demo-output.png`

Optional local validation:

```powershell
python -m pytest tests/test_smoke.py -q
```

### Session 3: Variance and Dispersion Trading

Repo: `variance-dispersion`

Command:

```powershell
python examples/variance_dispersion_demo.py
```

Capture:

- terminal output showing simulated variance estimate and settlement
- no private local paths
- no live data

Suggested screenshot:

- `assets/screenshots/variance-dispersion-demo-output.png`

Optional local validation:

```powershell
python -m pytest tests/test_smoke.py -q
```

## Visual Asset Capture Plan

Capture these before updating README image links:

1. Strategy guide preview: one polished player-facing slide.
2. Printable card preview: one card sheet with the game-card format visible.
3. Leaderboard workbook preview: simulated placeholder teams only.
4. Final tournament mockup: simulated placeholder standings only.
5. Terminal demo screenshots: one clean output image per source repo.

Do not claim screenshots exist until the files are present in `assets/screenshots/`.

## README Placement Plan

- Put the strategy guide preview near "Why This Exists".
- Put the printable card sheet preview near "What The Game Teaches" or "Five-Session Structure".
- Put the leaderboard preview near "What I Built".
- Put terminal screenshots below their corresponding demo commands.
- Put the final tournament mockup near the Session 5 / tournament description.
- Use relative image paths only.
- Caption every terminal or scoring image as simulated educational output.

## GIF / Video Ideas

Optional assets:

- selecting a regime card and shock card
- running a demo script from a clean terminal
- showing a payoff chart update
- showing variance estimate tightening
- updating the leaderboard workbook
- walking through final tournament scoring

Keep GIFs short:

- 5-12 seconds each.
- Crop out private paths.
- Use placeholder teams.
- No live market data.

## What Not To Show Publicly

Do not show:

- credentials
- GitHub tokens
- private remotes
- private local paths
- private Obsidian notes
- personal documents
- live brokerage screens
- live WRDS, CRSP, EDGAR, ORATS, broker, or market-data workflows
- claims of alpha, Sharpe, strategy returns, portfolio returns, or real trading performance
- real participant names without permission
- screenshots that imply public adoption, production usage, or live trading

## Capture Order

1. Capture PowerPoint strategy guide preview.
2. Capture printable card sheet preview.
3. Capture leaderboard workbook preview with placeholder teams.
4. Capture final tournament mockup.
5. Capture `mm-simulator` terminal demo.
6. Capture `greeks-payoffs` terminal demo.
7. Capture `variance-dispersion` terminal demo.
8. Optionally capture folder tree or smoke-test output.
9. Review every image at full size for private paths, secrets, real names, and unsupported claims.
10. Update README image links only after review.

## Before Publishing

- rotate/revoke exposed credential
- choose license
- add `LICENSE`
- review source cleanup commits
- capture screenshots
- replace placeholder repo links with public links
- verify every demo command still runs
- verify screenshot filenames match README references
- confirm every example is clearly labeled as simulated
