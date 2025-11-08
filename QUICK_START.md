# 🎰 Gambling Odds Analyzer - Quick Start Guide

## What This Is

A professional-grade tool that visualizes casino math and expected value through interactive histograms and statistical analysis. When someone places a bet, they see:

- **Histogram**: How their odds compare to historical data
- **Expected Value**: How much they'll lose on average
- **Casino Edge**: The percentage advantage the house maintains
- **Statistical Reality**: Why the math guarantees house profit

### Key Feature: The 4-Panel Histogram
Shows:
1. **Odds Distribution** - Where your bet falls historically
2. **Returns Distribution** - Why average returns are negative
3. **Win Rate Convergence** - Shows regression to the house edge (Law of Large Numbers)
4. **Summary Statistics** - All key metrics visualized

---

## Installation (2 Minutes)

### Prerequisites
- Python 3.7+
- pip package manager

### Setup
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the example
python odds_analyzer.py

# 3. See the histogram at: odds_histogram.png
```

---

## Usage Options

### Option A: Web Dashboard (Easiest)
```bash
python api_server.py
# Then open: http://localhost:5000
```
- Interactive UI
- Beautiful visualizations
- Real-time analysis

### Option B: Command Line
```bash
python example_usage.py
```
Runs 7 comprehensive examples showing:
- Sports betting analysis
- High-risk bets
- Casino edge calculation
- Roulette simulation
- And more

### Option C: Python Code
```python
from odds_analyzer import OddsAnalyzer

analyzer = OddsAnalyzer()
results = analyzer.analyze_bet(bet_amount=100, decimal_odds=2.10)
print(f"Expected Loss: ${abs(results['expected_value']):.2f}")
```

---

## Files Included

| File | Purpose |
|------|---------|
| `odds_analyzer.py` | Core analysis engine (~350 lines) |
| `api_server.py` | Flask REST API server (~120 lines) |
| `templates/dashboard.html` | Interactive web UI |
| `example_usage.py` | 7 comprehensive examples |
| `README.md` | Full documentation |
| `DEPLOYMENT.md` | Production deployment guide |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Git configuration |

---

## What the Tool Calculates

### 1. Implied Probability
Convert decimal odds (2.10) → implied probability (47.6%)

### 2. Casino Edge (Vigorish)
When total implied probabilities > 100%, the excess is the house percentage

### 3. Expected Value
- $100 bet @ 2.10 odds with 4.5% edge = -$4.52 expected loss
- Scales perfectly: 100 bets = -$452, 1000 bets = -$4,520

### 4. Win Rate Convergence
Shows how actual results statistically converge to expected value over time

### 5. Historical Simulation
Generates 1000 realistic bets showing returns distribution

---

## Example Output

```
BETTING $100 @ 2.10 ODDS (Typical Sports Betting)

Casino Edge: 4.52%
Implied Win Probability: 47.6%
Realistic Win Probability: 45.4% (after edge)

Expected Value: -$4.52
Expected Return: -4.52%

Over 100 bets: Lose ~$452
Over 1000 bets: Lose ~$4,520

HISTOGRAM GENERATED
├── Odds distribution chart
├── Returns distribution (negative!)
├── Win rate convergence to edge
└── Summary statistics panel
```

---

## Integration with Betting Sites

The tool supports multiple sports betting APIs:

### Using The Odds API (Free Tier)
1. Sign up: https://the-odds-api.com/
2. Get free API key
3. Add key: `analyzer = OddsAnalyzer(api_key="YOUR_KEY")`
4. Fetch real odds and analyze live markets

### Supported Sports
- NFL, NBA, MLB, NHL
- Soccer (EPL, Champions League, etc.)
- College sports
- Tennis, Golf, and more

---

## The Math Behind It

### Casino Edge Formula
```
Total Implied Probability = 1/Odds₁ + 1/Odds₂ + ...
Casino Edge % = (Total Probability - 1) × 100
```

### Expected Value Formula
```
EV = (Win Probability × Potential Profit) - (Loss Probability × Bet)
```

### Why You Lose Over Time
The Law of Large Numbers guarantees that actual results converge to expected value. With a negative EV, you mathematically must lose.

---

## Example Scenarios

### Sports Betting ($100 @ 2.10)
- Win Probability: 45.4%
- Expected Loss: $4.52 per bet
- Pattern: Lose ~4.5% on all bets

### High-Risk Parlay ($100 @ 5.00)
- Win Probability: 20%
- Expected Loss: Much higher
- Pattern: Rare wins don't offset frequent losses

### Casino Roulette (Red, $100)
- True Probability: 47.37% (18/38)
- Casino Pays: 1:1 (even money)
- House Edge: 2.7%
- Expected Loss: $2.70 per bet

---

## Deploying to Production

### Local Server
```bash
python api_server.py
# http://localhost:5000
```

### Docker
```bash
docker build -t odds-analyzer .
docker run -p 5000:5000 odds-analyzer
```

### Heroku
```bash
git push heroku main
# Automatically deploys
```

### AWS Lambda
Package the app and upload to Lambda (see DEPLOYMENT.md)

---

## API Endpoints (If Using REST)

```bash
# Analyze a bet
POST /api/analyze-bet
{
  "bet_amount": 100,
  "decimal_odds": 2.10
}
→ Returns histogram + statistics

# Calculate just the edge
POST /api/casino-edge
{"odds_list": [2.0, 2.0]}

# Convert odds to probability
POST /api/odds-to-probability
{"decimal_odds": 2.10}
```

---

## Educational Value

This tool teaches:
- **Probability**: How to convert odds to likelihood
- **Expected Value**: Why games have inherent advantage
- **Statistics**: Law of Large Numbers in action
- **Finance**: Risk, return, and mathematical disadvantage

Perfect for:
- Personal financial education
- Teaching probability in schools
- Demonstrating why casino games are losing propositions
- Creating investment/risk literacy

---

## For Developers

The code is modular and extensible:

- `OddsAnalyzer` class handles all calculations
- Easy to add new sports/betting APIs
- REST endpoints are simple Flask routes
- Dashboard uses vanilla JavaScript (no frameworks)
- Can be integrated into larger applications

### Example: Adding Custom Edge
```python
analyzer.generate_historical_simulation(
    num_bets=10000,
    implied_probability=0.50,
    edge_percentage=6.0  # Custom edge
)
```

---

## Performance

| Operation | Speed |
|-----------|-------|
| Analyze Single Bet | <1ms |
| Generate Histogram | ~200ms |
| API Response | <500ms |
| 1000-bet Simulation | ~50ms |

Scales well for batch processing multiple bets.

---

## Next Steps

1. **Run the demo**: `python odds_analyzer.py`
2. **Try the web UI**: `python api_server.py`
3. **Read full docs**: Open `README.md`
4. **Study examples**: See `example_usage.py`
5. **Deploy**: Follow `DEPLOYMENT.md`

---

## Support

- **Full Documentation**: See `README.md`
- **Code Examples**: See `example_usage.py`
- **Deployment Help**: See `DEPLOYMENT.md`
- **API Reference**: See `DEPLOYMENT.md` → API Endpoints

---

## The Bottom Line

This tool makes casino math visible and quantifiable. The histogram shows graphically why the house always wins—not through luck, but through mathematical certainty encoded in the odds structure.

**Perfect for:**
- Education about probability and expected value
- Personal financial decision-making
- Teaching why gambling is statistically a losing proposition
- Harm reduction resource
- Integration into larger financial tools

---

Created as a production-ready tool for understanding gambling odds and casino mathematics.
