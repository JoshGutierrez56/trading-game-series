# Repository Map

Educational simulation only. Not investment advice. No real trading performance claims.

## Current Repos

### `mm-simulator` -> Session 1

Purpose:

- supports Market Making Basics
- models opportunity cards, player decisions, positions, and simulated scoring

Current status:

- cleanup branch exists
- deterministic demo exists
- smoke test exists
- README updated with educational framing

### `greeks-payoffs` -> Session 2

Purpose:

- supports Greeks and Options Payoffs
- models simplified option payoff, fair value, Greeks, quotes, and settlement

Current status:

- cleanup branch exists
- deterministic demo exists
- smoke tests exist
- README updated with Session 2 framing

### `variance-dispersion` -> Session 3

Purpose:

- supports Variance and Dispersion Trading
- models variance estimates, quote calibration, and simulated settlement

Current status:

- cleanup branch exists
- deterministic demo exists
- smoke test exists
- README updated with Session 3 framing

## Future Extensions

### Crisis / Scenario Layer -> Session 4

Future scope:

- crisis regime cards
- liquidity freezes
- drawdown penalties
- hedge effectiveness scoring
- cash and capital-preservation mechanics

### Tournament Wrapper -> Session 5

Future scope:

- multi-round tournament flow
- regime rotation
- final pitch scoring
- cross-session leaderboard integration
- award/certificate generation

## Publishing Recommendation

Start with this landing repo as the public entry point:

- `trading-game-series`

Then link to:

- `mm-simulator`
- `greeks-payoffs`
- `variance-dispersion`

Only link the source repos after Josh reviews the cleanup commits, rotates the exposed credential, chooses a license, and decides which repos should be public.
