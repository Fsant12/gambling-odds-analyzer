# 🎰 Gambling Odds Analysis & Casino Edge Calculator

## Overview

This tool creates visual histograms and statistical analysis of gambling odds, showing users the **actual casino edge against them** through historical data. When a user places a bet, they see:

- **Odds histogram** showing how their bet compares to historical data
- **Expected value calculation** (how much they'll lose on average)
- **Casino edge breakdown** (vigorish/house percentage)
- **Statistical reality** of why the house always wins

### Educational Purpose
This is fundamentally a **harm-reduction tool**. Rather than encourage gambling, it makes the statistical disadvantage visible and quantifiable. Users see the exact math of why they lose money.

---

## Features

### Core Analytics
- **Casino Edge Calculation**: Shows the vigorish (the percentage advantage the house maintains)
- **Expected Value Analysis**: Calculates expected profit/loss for any bet
- **Probability Conversion**: Converts odds to implied probabilities
- **Historical Simulation**: Generates realistic 1000+ bet simulations showing convergence to the house edge

### Visualizations (4-Panel Histogram)
1. **Odds Distribution**: Shows historical odds and where user's bet falls
2. **Returns Distribution**: Demonstrates the negative expected returns due to casino edge
3. **Win Rate Convergence**: Shows how actual results converge to mathematical predictions over time (the Law of Large Numbers in action)
4. **Summary Statistics**: Expected value, probabilities, and casino metrics

### Integration Options
- **Standalone Python**: Use `odds_analyzer.py` for command-line analysis
- **REST API**: Flask server with JSON endpoints (`api_server.py`)
- **Web Dashboard**: Interactive HTML interface to visualize bets

---

## Installation

### 1. Clone/Download Files
```bash
cd ~/gambling-odds-analyzer
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Optional: Get Real Odds API Key
- Sign up free at: https://the-odds-api.com/
- Free tier: 500 requests/month
- Add key to analyzer for live sports betting odds

---

## Usage

### Option 1: Command-Line Analysis

```python
from odds_analyzer import OddsAnalyzer

# Initialize
analyzer = OddsAnalyzer()

# Analyze a bet
results = analyzer.analyze_bet(
    bet_amount=100,        # Betting $100
    decimal_odds=2.10,     # Odds of 2.10 (typical for sports)
    sport='soccer_epl'     # Optional: specify sport
)

# Access results
print(f"Expected Value: ${results['expected_value']:.2f}")
print(f"Expected Return: {results['expected_value_pct']:.2f}%")
print(f"Historical Win Rate: {results['historical_data']['win_rate']:.1f}%")
```

### Option 2: Web API (Flask Server)

```bash
# Start server
python api_server.py

# Server runs on http://localhost:5000
```

Then open browser to: `http://localhost:5000`

#### API Endpoints:

**POST /api/analyze-bet**
```bash
curl -X POST http://localhost:5000/api/analyze-bet \
  -H "Content-Type: application/json" \
  -d '{
    "bet_amount": 100,
    "decimal_odds": 2.10,
    "sport": "soccer_epl"
  }'
```

Response:
```json
{
  "status": "success",
  "user_bet": {
    "amount": 100,
    "odds": 2.10,
    "implied_probability": 0.476,
    "casino_edge": 4.52
  },
  "expected_value": {
    "absolute": -4.52,
    "percentage": -4.52,
    "expected_loss_100_bets": 452,
    "expected_loss_1000_bets": 4520
  },
  "histogram": "data:image/png;base64,..."
}
```

**POST /api/casino-edge**
```bash
curl -X POST http://localhost:5000/api/casino-edge \
  -H "Content-Type: application/json" \
  -d '{"odds_list": [2.0, 2.0]}'
```

**POST /api/expected-value**
```bash
curl -X POST http://localhost:5000/api/expected-value \
  -H "Content-Type: application/json" \
  -d '{
    "bet_amount": 100,
    "decimal_odds": 2.10,
    "win_probability": 0.45
  }'
```

**POST /api/odds-to-probability**
```bash
curl -X POST http://localhost:5000/api/odds-to-probability \
  -H "Content-Type: application/json" \
  -d '{"decimal_odds": 2.10}'
```

### Option 3: Interactive Web Dashboard

1. Start Flask server: `python api_server.py`
2. Open browser: `http://localhost:5000`
3. Enter bet amount and odds
4. Click "Analyze Bet"
5. See histogram and statistics instantly

---

## How Casino Edge Works

### Example
**Bet:** $100 at 2.10 odds on a 50/50 event

**Fair Odds (No Casino Edge):**
- Implied probability: 47.6%
- If truly 50/50, you should win sometimes at 2.10
- But casinos never offer fair odds

**With Casino Edge (4.52% typical for sports):**
- Adjusted win probability: 47.6% × (1 - 4.52%) = 45.4%
- Expected Value: $100 × (0.454 × 2.10 - 0.546 × 1) = -$4.52
- **Expected loss: $4.52 per $100 bet, or 4.52%**

**Over Time:**
- 100 bets: Lose ~$452
- 1000 bets: Lose ~$4,520
- 10,000 bets: Lose ~$45,200

This is **not bad luck**—it's mathematical certainty. The Law of Large Numbers guarantees convergence to the expected value.

---

## Histogram Interpretation

### Panel 1: Odds Distribution
- Blue bars = historical odds from 1000 simulated bets
- Red line = your bet's odds
- Shows your bet in context of market

### Panel 2: Returns Distribution
- Coral bars = return distribution from those 1000 bets
- Red dashed line = average return (always negative due to edge)
- Shows why the house profits consistently

### Panel 3: Win Rate Convergence
- Green line = cumulative win rate as number of bets increases
- Orange dashed line = long-term expected win rate
- **Key insight:** Line converges to edge-adjusted probability (never reaches 50%)
- Demonstrates the Law of Large Numbers

### Panel 4: Summary Statistics
- Shows all key metrics and expected losses
- Red warning color emphasizes losing position
- Educational breakdown of casino math

---

## Key Metrics Explained

| Metric | Meaning | Example |
|--------|---------|---------|
| **Casino Edge** | Percentage advantage house maintains | 4.52% |
| **Implied Probability** | What odds say about likelihood | 47.6% (at 2.10) |
| **Adjusted Probability** | Real likelihood after edge | 45.4% |
| **Expected Value** | Average profit/loss per bet | -$4.52 |
| **Win Rate** | Historical/simulated win percentage | 45.4% |
| **Vigorish** | Another term for casino edge | Same as edge |

---

## Real-World Usage

### Sports Betting Integration
```python
# Connect to real odds API
analyzer = OddsAnalyzer(api_key="YOUR_ODDS_API_KEY")

# Fetch real sports betting odds
odds_data = analyzer.fetch_real_odds(sport='nfl_regular_season')

# Analyze a real upcoming game
results = analyzer.analyze_bet(
    bet_amount=100,
    decimal_odds=1.95,
    sport='nfl_regular_season'
)
```

### Casino Games
```python
# Roulette: 18/37 probability (American)
roulette_prob = 18/37  # 48.65%
roulette_edge = calculate_casino_edge([1.95, 1.95])  # Typical casino odds

# Blackjack: House edge typically 0.5-2%
# Can adjust in the edge_percentage parameter
```

### Fantasy Sports
```python
# Many fantasy platforms show odds
# Use same tool to analyze any bet
results = analyzer.analyze_bet(
    bet_amount=50,
    decimal_odds=2.50,
    sport='nfl_fantasy_contest'
)
```

---

## Mathematical Foundations

### Expected Value Formula
```
EV = (Probability of Win × Potential Profit) - (Probability of Loss × Bet Amount)
EV = (P_win × (Odds - 1) × Bet) - (P_loss × Bet)
```

### Casino Edge from Odds
```
Total Probability = Sum of (1 / Each Odds)
Casino Edge = (Total Probability - 1) × 100%
```

When total implied probability > 1, the difference is guaranteed house profit.

### Law of Large Numbers
As number of bets → ∞, actual results → Expected Value

This guarantees:
- Casinos always profit on average
- No amount of "luck" changes the math
- The edge compounds relentlessly

---

## Files Included

```
.
├── odds_analyzer.py          # Core analysis engine
├── api_server.py             # Flask REST API
├── templates/
│   └── dashboard.html        # Web UI
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

---

## Deployment

### Local Development
```bash
python api_server.py
# Open http://localhost:5000
```

### Production (Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api_server:app
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "api_server:app"]
```

```bash
docker build -t odds-analyzer .
docker run -p 5000:5000 odds-analyzer
```

---

## Ethical Considerations

### This Tool's Purpose
- **NOT** designed to make gambling appealing
- **IS** designed to make casino math transparent
- Shows why gambling is statistically a losing proposition
- Educational harm-reduction resource

### Responsible Use
1. Show this to people considering gambling
2. Highlight the casino edge as the key insight
3. Use as educational material about probability
4. Help people understand they cannot "beat the math"

### Limitations
- Cannot account for skill in games like poker (where player skill matters)
- Assumes random outcomes (true for casino games, mostly for sports betting)
- Doesn't model betting systems or "strategies" (none can overcome the edge)

---

## Advanced Features

### Custom Edge Percentages
```python
# Simulate different edge levels
for edge in [0.5, 2, 4, 6, 8]:
    historical = analyzer.generate_historical_simulation(
        num_bets=10000,
        implied_probability=0.50,
        edge_percentage=edge
    )
    print(f"Edge {edge}%: Win rate {historical['win_rate']:.1f}%")
```

### Batch Analysis
```python
# Analyze multiple bets
bets = [
    {'amount': 100, 'odds': 2.10},
    {'amount': 50, 'odds': 3.50},
    {'amount': 200, 'odds': 1.80},
]

for bet in bets:
    results = analyzer.analyze_bet(bet['amount'], bet['odds'])
    print(f"${bet['amount']} @ {bet['odds']}: EV = ${results['expected_value']:.2f}")
```

### Custom Probability Models
```python
# Override probability calculation for skill-based games
def custom_probability_model(odds, user_skill):
    # User skill can increase actual win probability above implied
    base_prob = analyzer.calculate_implied_probability(odds)
    return base_prob * (1 + user_skill * 0.10)
```

---

## Support & Resources

### Understanding Odds
- **Decimal Odds** (2.10): Multiply bet by this for total return
- **American Odds** (+110): Add to bet; convert to decimal: 1 + (110/100) = 2.10
- **Fractional Odds** (11/10): Add 1 to fraction; 1 + (11/10) = 2.10

### Probability Concepts
- **Implied Probability**: What the odds say about likelihood
- **Adjusted Probability**: Real probability after casino edge
- **Expected Value**: Long-term average outcome
- **Law of Large Numbers**: Results converge to expected value with enough trials

### Further Reading
- "Fooled by Randomness" by Nassim Nicholas Taleb
- Mathematical probability theory
- Behavioral economics and gambling fallacies

---

## License & Attribution

Created as an educational tool to demonstrate casino math and expected value.

Feel free to use, modify, and distribute for educational purposes.

---

## FAQ

**Q: Can I "beat" the casino edge with a betting system?**
A: No. No betting system can overcome a negative expected value. The mathematics are immutable.

**Q: What if I'm really good at predicting?**
A: Even with 55% accuracy (better than most), the casino edge still results in losses at typical odds.

**Q: Should I use this to gamble more?**
A: No. This tool should discourage gambling, not encourage it.

**Q: Can I connect to real sportsbooks?**
A: Yes, via The Odds API (sports.com, DraftKings, FanDuel all have APIs).

**Q: Does this work for poker/skill games?**
A: It shows the edge, but skill can overcome it in poker. However, rake/entry fees still create a disadvantage.

---

## Contact

For questions or suggestions, feel free to reach out.

Remember: **The house edge is mathematical, not luck.**
