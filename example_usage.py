"""
Example Usage & Testing Script
Demonstrates how to use the Odds Analyzer in different scenarios
"""

from odds_analyzer import OddsAnalyzer

print("="*70)
print("GAMBLING ODDS ANALYZER - EXAMPLE USAGE")
print("="*70)

# Initialize analyzer
analyzer = OddsAnalyzer()

# ============================================================================
# EXAMPLE 1: Simple Sports Bet
# ============================================================================
print("\n\n" + "="*70)
print("EXAMPLE 1: Sports Betting (Soccer)")
print("="*70)
print("\nScenario: Betting $100 on a soccer match")
print("Your bet: 2.10 odds (typical for -110 in American)")

results1 = analyzer.analyze_bet(
    bet_amount=100,
    decimal_odds=2.10,
    sport='soccer_epl'
)

# ============================================================================
# EXAMPLE 2: Higher Odds (Riskier Bet)
# ============================================================================
print("\n\n" + "="*70)
print("EXAMPLE 2: Higher Odds Parlay Bet")
print("="*70)
print("\nScenario: $50 on a parlay at 4.5 odds (much riskier)")

results2 = analyzer.analyze_bet(
    bet_amount=50,
    decimal_odds=4.50,
    sport='nfl'
)

# ============================================================================
# EXAMPLE 3: Comparison - Multiple Bet Analysis
# ============================================================================
print("\n\n" + "="*70)
print("EXAMPLE 3: Comparing Multiple Bets")
print("="*70)

bets = [
    {'amount': 100, 'odds': 1.95, 'name': 'Even Money (Safe)'},
    {'amount': 100, 'odds': 2.50, 'name': 'Mid-Range'},
    {'amount': 100, 'odds': 5.00, 'name': 'Long Shot'},
]

print("\n{:<20} {:<10} {:<15} {:<15}".format("Bet Type", "Odds", "Expected Value", "% Return"))
print("-" * 60)

for bet in bets:
    implied_prob = analyzer.calculate_implied_probability(bet['odds'])
    # Assume 4.5% typical sports edge
    adjusted_prob = implied_prob * (1 - 4.5/100)
    ev, ev_pct = analyzer.calculate_expected_value(
        bet['amount'], 
        bet['odds'], 
        adjusted_prob
    )
    print("{:<20} {:<10.2f} ${:<14.2f} {:<14.2f}%".format(
        bet['name'],
        bet['odds'],
        ev,
        ev_pct
    ))

# ============================================================================
# EXAMPLE 4: Understanding Casino Edge
# ============================================================================
print("\n\n" + "="*70)
print("EXAMPLE 4: How Casino Edge Works")
print("="*70)

print("\nScenario: Single match, two possible outcomes")
print("\nOdds offered by bookmaker:")
print("  Team A: 2.00 (fair for 50/50)")
print("  Team B: 2.00 (fair for 50/50)")

odds_pair = [2.00, 2.00]
edge = analyzer.calculate_casino_edge(odds_pair)

print(f"\nCalculation:")
print(f"  Implied prob Team A: 1/2.00 = 50.0%")
print(f"  Implied prob Team B: 1/2.00 = 50.0%")
print(f"  Total probability: 50.0% + 50.0% = 100.0%")
print(f"\nResult: {edge:.2f}% casino edge (fair odds here)")

# More realistic example
print("\n" + "-"*70)
print("More realistic example with typical -110 bookmaker odds:")
print("\nOdds offered:")
print("  Team A: 1.91 (-110)")
print("  Team B: 1.91 (-110)")

odds_pair2 = [1.91, 1.91]
edge2 = analyzer.calculate_casino_edge(odds_pair2)

print(f"\nCalculation:")
print(f"  Implied prob Team A: 1/1.91 = 52.4%")
print(f"  Implied prob Team B: 1/1.91 = 52.4%")
print(f"  Total probability: 52.4% + 52.4% = 104.8%")
print(f"\nResult: {edge2:.2f}% casino edge")
print(f"This means the bookmaker keeps 4.8 cents for every dollar wagered")

# ============================================================================
# EXAMPLE 5: Casino Games (Roulette Simulation)
# ============================================================================
print("\n\n" + "="*70)
print("EXAMPLE 5: Casino Game Simulation (American Roulette)")
print("="*70)

print("\nScenario: Betting on RED in American Roulette")
print("  - 18 red, 18 black, 2 green (38 total)")
print("  - True probability: 18/38 = 47.37%")
print("  - Casino pays: 1:1 (even money, odds = 2.0)")

roulette_win_prob = 18/38
roulette_odds = 2.0
roulette_ev, roulette_ev_pct = analyzer.calculate_expected_value(
    bet_amount=100,
    decimal_odds=roulette_odds,
    win_probability=roulette_win_prob
)

print(f"\nExpected Value per $100 bet: ${roulette_ev:.2f}")
print(f"Expected Return: {roulette_ev_pct:.2f}%")
print(f"House Edge: {abs(roulette_ev_pct):.2f}%")

# ============================================================================
# EXAMPLE 6: The Convergence Effect - Why You Can't "Get Lucky"
# ============================================================================
print("\n\n" + "="*70)
print("EXAMPLE 6: The Law of Large Numbers")
print("="*70)

print("\nWith a 4.5% casino edge bet of $100:")
print("\nNumber of Bets    | Expected Loss | Total Capital Needed")
print("-" * 60)

edge_pct = 4.5
bet_size = 100

for num_bets in [10, 100, 1000, 10000]:
    expected_loss = abs(edge_pct / 100 * num_bets * bet_size)
    total_capital = num_bets * bet_size
    print(f"{num_bets:<17} | ${expected_loss:>12.2f} | ${total_capital:>18.2f}")

print("\nKey insight: The more you bet, the more certain the loss")
print("This is mathematical certainty, not luck")

# ============================================================================
# EXAMPLE 7: Understanding Odds Formats
# ============================================================================
print("\n\n" + "="*70)
print("EXAMPLE 7: Converting Between Odds Formats")
print("="*70)

# Different ways to express the same odds
decimal = 2.10
american = (decimal - 1) * 100  # +110
fractional = decimal - 1  # 11/10

print(f"\nAll these express the same odds:")
print(f"  Decimal: {decimal}")
print(f"  American: +{american:.0f}")
print(f"  Fractional: {fractional:.1f}/1 or 11/10")

implied_prob = analyzer.calculate_implied_probability(decimal)
print(f"  Implied Probability: {implied_prob*100:.1f}%")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n\n" + "="*70)
print("KEY TAKEAWAYS")
print("="*70)

print("""
1. CASINO EDGE IS REAL
   - Every bet has a negative expected value (except fair games)
   - The edge is mathematical, not luck-based

2. EXPECTED VALUE DETERMINES OUTCOMES
   - Over many bets, actual results converge to expected value
   - No betting system can overcome a negative EV

3. SIZE MATTERS, BUT NOT HOW YOU THINK
   - Bigger bets don't change the percentage loss
   - They just make losses bigger in absolute dollars
   - Higher risk bets (4.5+ odds) lose money faster

4. TIME IS YOUR ENEMY
   - 10 bets: could be lucky
   - 100 bets: probably close to expected value
   - 1000+ bets: almost certainly matches expected value

5. THE ONLY WAY TO WIN
   - Don't gamble with negative EV bets
   - If you must: find positive EV opportunities
   - This is rare and requires significant expertise

USE THIS TOOL TO:
✓ Understand why you lose money
✓ See the casino math clearly  
✓ Make informed decisions about gambling
✓ Teach others about probability and expected value
""")

print("="*70)
print("For more information, see README.md")
print("="*70)
