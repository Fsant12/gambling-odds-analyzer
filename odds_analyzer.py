"""
Gambling Odds Histogram & Casino Edge Analyzer
Shows historical odds distribution and where user's bet falls statistically
Educational tool to visualize the statistical disadvantage against casino edge
"""

import requests
import json
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import seaborn as sns

class OddsAnalyzer:
    """Analyzes betting odds and visualizes casino edge against historical data"""
    
    def __init__(self, api_key: str = None):
        """
        Initialize with optional API key for The Odds API
        Free tier: https://the-odds-api.com/
        """
        self.api_key = api_key
        self.odds_api_url = "https://api.the-odds-api.com/v4"
        self.historical_data = []
        
    def calculate_implied_probability(self, decimal_odds: float) -> float:
        """
        Convert decimal odds to implied probability
        Decimal odds = 1 / probability
        """
        if decimal_odds <= 0:
            return 0
        return 1 / decimal_odds
    
    def calculate_casino_edge(self, odds_list: List[float]) -> float:
        """
        Calculate casino edge (overround/vigorish)
        When probabilities sum > 1, the difference is the edge
        """
        total_probability = sum(self.calculate_implied_probability(odds) 
                               for odds in odds_list)
        return (total_probability - 1) * 100 if total_probability > 0 else 0
    
    def calculate_expected_value(self, bet_amount: float, 
                                decimal_odds: float, 
                                win_probability: float) -> Tuple[float, float]:
        """
        Calculate expected value of a bet
        EV = (win_prob * potential_win) - (loss_prob * bet_amount)
        """
        potential_win = bet_amount * (decimal_odds - 1)
        loss_probability = 1 - win_probability
        ev = (win_probability * potential_win) - (loss_probability * bet_amount)
        ev_percentage = (ev / bet_amount) * 100 if bet_amount > 0 else 0
        return ev, ev_percentage
    
    def generate_historical_simulation(self, num_bets: int = 1000, 
                                      implied_probability: float = 0.5,
                                      edge_percentage: float = 4.5) -> Dict:
        """
        Generate simulated historical betting data
        Realistic casino edge typically 2-5% for most sports bets
        """
        # Adjust probability down for casino edge
        adjusted_prob = implied_probability * (1 - edge_percentage/100)
        
        # Simulate outcomes: 1 for win, 0 for loss
        outcomes = np.random.binomial(1, adjusted_prob, num_bets)
        
        # Generate decimal odds (typically 1.5 to 5.0 range)
        odds = np.random.uniform(1.5, 4.5, num_bets)
        
        # Calculate returns for each bet ($100 base bet)
        bet_amount = 100
        returns = []
        for outcome, odd in zip(outcomes, odds):
            if outcome == 1:
                return_amount = bet_amount * odd
            else:
                return_amount = -bet_amount
            returns.append(return_amount)
        
        return {
            'outcomes': outcomes,
            'odds': odds,
            'returns': returns,
            'win_rate': outcomes.mean() * 100,
            'avg_return': np.mean(returns),
            'total_return_100_bets': np.sum(returns[:100])
        }
    
    def fetch_real_odds(self, sport: str = 'soccer_epl') -> Dict:
        """
        Fetch real odds from The Odds API
        Requires free API key from https://the-odds-api.com/
        """
        if not self.api_key:
            print("⚠️  No API key provided. Using simulated data instead.")
            return None
        
        try:
            params = {
                'api_key': self.api_key,
                'regions': 'us',
                'markets': 'h2h',
                'oddsFormat': 'decimal'
            }
            
            response = requests.get(
                f"{self.odds_api_url}/sports/{sport}/events",
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
            
        except Exception as e:
            print(f"⚠️  Error fetching odds: {e}")
            return None
    
    def create_odds_histogram(self, user_bet: Dict, 
                             historical_data: Dict,
                             save_path: str = '/home/claude/odds_histogram.png'):
        """
        Create comprehensive visualization showing:
        1. Historical odds distribution
        2. Casino edge visualization
        3. User's bet position in the distribution
        4. Expected value comparison
        """
        
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Gambling Odds Analysis: Casino Edge vs Your Bet', 
                     fontsize=16, fontweight='bold', y=0.995)
        
        # 1. Odds Distribution Histogram
        ax1 = axes[0, 0]
        ax1.hist(historical_data['odds'], bins=30, alpha=0.7, 
                color='steelblue', edgecolor='black', label='Historical Odds')
        ax1.axvline(user_bet['decimal_odds'], color='red', linestyle='--', 
                   linewidth=2.5, label=f"Your Bet: {user_bet['decimal_odds']:.2f}")
        ax1.set_xlabel('Decimal Odds', fontweight='bold')
        ax1.set_ylabel('Frequency', fontweight='bold')
        ax1.set_title('Odds Distribution')
        ax1.legend()
        ax1.grid(axis='y', alpha=0.3)
        
        # 2. Returns Distribution (showing casino edge effect)
        ax2 = axes[0, 1]
        ax2.hist(historical_data['returns'], bins=40, alpha=0.7, 
                color='coral', edgecolor='black')
        ax2.axvline(0, color='black', linestyle='-', linewidth=1, alpha=0.5)
        ax2.axvline(historical_data['avg_return'], color='darkred', 
                   linestyle='--', linewidth=2, label=f"Average Return: ${historical_data['avg_return']:.2f}")
        ax2.set_xlabel('Return on $100 Bet', fontweight='bold')
        ax2.set_ylabel('Frequency', fontweight='bold')
        ax2.set_title('Historical Returns Distribution\n(Negative due to Casino Edge)')
        ax2.legend()
        ax2.grid(axis='y', alpha=0.3)
        
        # 3. Win Rate Over Time (cumulative)
        ax3 = axes[1, 0]
        cumulative_wins = np.cumsum(historical_data['outcomes'])
        cumulative_attempts = np.arange(1, len(historical_data['outcomes']) + 1)
        cumulative_rate = (cumulative_wins / cumulative_attempts) * 100
        ax3.plot(cumulative_attempts, cumulative_rate, linewidth=2, color='green', label='Cumulative Win Rate')
        if historical_data['win_rate'] > 0:
            ax3.axhline(historical_data['win_rate'], color='orange', linestyle='--', 
                       linewidth=2, label=f"Long-term Rate: {historical_data['win_rate']:.1f}%")
        ax3.axhline(50, color='gray', linestyle=':', linewidth=1, alpha=0.5, label='50% (Fair Odds)')
        ax3.set_xlabel('Number of Bets', fontweight='bold')
        ax3.set_ylabel('Win Rate (%)', fontweight='bold')
        ax3.set_title('Win Rate Convergence\n(Shows Regression to Casino Edge)')
        ax3.legend()
        ax3.grid(alpha=0.3)
        ax3.set_ylim([20, 80])
        
        # 4. Expected Value Summary (text-based)
        ax4 = axes[1, 1]
        ax4.axis('off')
        
        # Calculate EV for user's bet
        implied_prob = self.calculate_implied_probability(user_bet['decimal_odds'])
        adjusted_prob = implied_prob * (1 - user_bet['casino_edge']/100)
        ev, ev_pct = self.calculate_expected_value(
            user_bet['bet_amount'],
            user_bet['decimal_odds'],
            adjusted_prob
        )
        
        # Create summary text
        summary_text = f"""
CASINO EDGE ANALYSIS & YOUR BET

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
YOUR BET
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Amount: ${user_bet['bet_amount']:.2f}
Odds: {user_bet['decimal_odds']:.2f}
Implied Win Probability: {implied_prob*100:.1f}%
Realistic Win Probability: {adjusted_prob*100:.1f}%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
EXPECTED VALUE (After Casino Edge)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Expected Value: ${ev:.2f}
Expected Return: {ev_pct:.2f}%
Potential Win: ${user_bet['bet_amount'] * (user_bet['decimal_odds']-1):.2f}
Likely Loss: ${user_bet['bet_amount']:.2f}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CASINO METRICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Casino Edge (Vigorish): {user_bet['casino_edge']:.2f}%
Historical Win Rate: {historical_data['win_rate']:.1f}%
Avg Historical Return: ${historical_data['avg_return']:.2f}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STATISTICAL REALITY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Over 100 bets: Expected loss ~${abs(ev_pct/100 * 100):.2f}
Over 1000 bets: Expected loss ~${abs(ev_pct/100 * 1000):.2f}

The casino edge means you lose money
on average. The histogram shows this
is not a matter of luck, but statistics.
"""
        
        ax4.text(0.05, 0.95, summary_text, transform=ax4.transAxes,
                fontsize=9, verticalalignment='top', fontfamily='monospace',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3))
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Histogram saved to: {save_path}")
        return fig
    
    def analyze_bet(self, bet_amount: float = 100, 
                   decimal_odds: float = 2.0,
                   sport: str = 'soccer_epl'):
        """
        Main method: Analyze a bet with full visualization and statistics
        """
        
        print("\n" + "="*60)
        print("GAMBLING ODDS ANALYSIS - CASINO EDGE CALCULATOR")
        print("="*60)
        
        # Generate or fetch historical data
        print("\n📊 Generating historical statistical data...")
        historical_data = self.generate_historical_simulation(
            num_bets=1000,
            implied_probability=self.calculate_implied_probability(decimal_odds),
            edge_percentage=4.5  # Typical sports betting edge
        )
        
        # Calculate metrics for user's bet
        implied_prob = self.calculate_implied_probability(decimal_odds)
        casino_edge = self.calculate_casino_edge([decimal_odds, 1/(1-implied_prob)])
        
        user_bet = {
            'bet_amount': bet_amount,
            'decimal_odds': decimal_odds,
            'implied_probability': implied_prob,
            'casino_edge': casino_edge
        }
        
        # Print analysis
        print(f"\n💰 YOUR BET:")
        print(f"   Amount: ${bet_amount:.2f}")
        print(f"   Odds: {decimal_odds:.2f}")
        print(f"   Implied Win Probability: {implied_prob*100:.1f}%")
        
        adjusted_prob = implied_prob * (1 - casino_edge/100)
        ev, ev_pct = self.calculate_expected_value(bet_amount, decimal_odds, adjusted_prob)
        
        print(f"\n⚠️  AFTER CASINO EDGE ({casino_edge:.2f}%):")
        print(f"   Realistic Win Probability: {adjusted_prob*100:.1f}%")
        print(f"   Expected Value: ${ev:.2f}")
        print(f"   Expected Return: {ev_pct:.2f}%")
        
        print(f"\n📈 HISTORICAL DATA (1000 simulated bets):")
        print(f"   Win Rate: {historical_data['win_rate']:.1f}%")
        print(f"   Average Return per Bet: ${historical_data['avg_return']:.2f}")
        print(f"   Over 100 bets: ${historical_data['avg_return']*100:.2f} total")
        
        print(f"\n⚡ KEY INSIGHT:")
        print(f"   After 1000 bets of ${bet_amount}, you'd lose ~${abs(ev_pct/100 * 1000):.2f}")
        print(f"   This is NOT bad luck - it's how casino math works.\n")
        
        # Create visualization
        self.create_odds_histogram(user_bet, historical_data)
        
        return {
            'user_bet': user_bet,
            'historical_data': historical_data,
            'expected_value': ev,
            'expected_value_pct': ev_pct
        }


# Example usage
if __name__ == "__main__":
    
    analyzer = OddsAnalyzer(api_key=None)  # No API key needed for demo
    
    # Analyze a sample bet
    results = analyzer.analyze_bet(
        bet_amount=100,
        decimal_odds=2.10,  # Typical sports betting odds
        sport='soccer_epl'
    )
    
    print("\n" + "="*60)
    print("Histogram and analysis complete!")
    print("="*60)
