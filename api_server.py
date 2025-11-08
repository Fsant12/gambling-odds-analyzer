"""
Flask Web API for Odds Histogram & Casino Edge Analysis
REST API endpoints for analyzing bets and generating visualizations
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import json
import io
import base64
from odds_analyzer import OddsAnalyzer
import matplotlib
matplotlib.use('Agg')

app = Flask(__name__)
CORS(app)

analyzer = OddsAnalyzer(api_key=None)

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'service': 'Odds Analyzer API'})

@app.route('/api/analyze-bet', methods=['POST'])
def analyze_bet():
    """
    Analyze a bet and return statistics + histogram
    POST body: {
        'bet_amount': 100,
        'decimal_odds': 2.10,
        'sport': 'soccer_epl'
    }
    """
    try:
        data = request.json
        bet_amount = float(data.get('bet_amount', 100))
        decimal_odds = float(data.get('decimal_odds', 2.0))
        
        if bet_amount <= 0 or decimal_odds <= 1:
            return jsonify({'error': 'Invalid bet parameters'}), 400
        
        # Run analysis
        results = analyzer.analyze_bet(bet_amount, decimal_odds)
        
        # Generate histogram and encode to base64
        import matplotlib.pyplot as plt
        fig = analyzer.create_odds_histogram(
            results['user_bet'],
            results['historical_data'],
            save_path='/tmp/histogram.png'
        )
        
        # Encode image to base64
        img_buffer = io.BytesIO()
        fig.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
        img_buffer.seek(0)
        img_base64 = base64.b64encode(img_buffer.read()).decode()
        plt.close(fig)
        
        return jsonify({
            'status': 'success',
            'user_bet': {
                'amount': results['user_bet']['bet_amount'],
                'odds': results['user_bet']['decimal_odds'],
                'implied_probability': results['user_bet']['implied_probability'],
                'casino_edge': results['user_bet']['casino_edge']
            },
            'historical': {
                'win_rate': results['historical_data']['win_rate'],
                'avg_return': results['historical_data']['avg_return'],
                'total_return_100_bets': results['historical_data']['total_return_100_bets']
            },
            'expected_value': {
                'absolute': results['expected_value'],
                'percentage': results['expected_value_pct'],
                'expected_loss_100_bets': abs(results['expected_value_pct']/100 * 100),
                'expected_loss_1000_bets': abs(results['expected_value_pct']/100 * 1000)
            },
            'histogram': f'data:image/png;base64,{img_base64}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/casino-edge', methods=['POST'])
def calculate_casino_edge():
    """
    Calculate casino edge (vigorish) given odds
    POST body: {
        'odds_list': [2.0, 2.0]
    }
    """
    try:
        data = request.json
        odds_list = data.get('odds_list', [])
        
        if not odds_list or len(odds_list) < 2:
            return jsonify({'error': 'Need at least 2 odds'}), 400
        
        edge = analyzer.calculate_casino_edge(odds_list)
        
        return jsonify({
            'casino_edge_percentage': edge,
            'odds': odds_list,
            'interpretation': f'The casino edge is {edge:.2f}%. You lose {edge:.2f}% on average over many bets.'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/expected-value', methods=['POST'])
def calculate_ev():
    """
    Calculate expected value for a specific bet
    POST body: {
        'bet_amount': 100,
        'decimal_odds': 2.10,
        'win_probability': 0.45
    }
    """
    try:
        data = request.json
        bet_amount = float(data.get('bet_amount', 100))
        decimal_odds = float(data.get('decimal_odds', 2.0))
        win_prob = float(data.get('win_probability', 0.5))
        
        ev, ev_pct = analyzer.calculate_expected_value(
            bet_amount, decimal_odds, win_prob
        )
        
        return jsonify({
            'expected_value': ev,
            'expected_value_percentage': ev_pct,
            'potential_win': bet_amount * (decimal_odds - 1),
            'potential_loss': bet_amount,
            'interpretation': f'This bet has an expected value of ${ev:.2f} ({ev_pct:.2f}%)' +
                            ('. You lose money on average.' if ev < 0 else '. You win money on average.')
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/odds-to-probability', methods=['POST'])
def odds_to_probability():
    """
    Convert decimal odds to implied probability
    POST body: {'decimal_odds': 2.0}
    """
    try:
        data = request.json
        odds = float(data.get('decimal_odds', 2.0))
        
        prob = analyzer.calculate_implied_probability(odds)
        
        return jsonify({
            'decimal_odds': odds,
            'implied_probability': prob,
            'implied_percentage': prob * 100
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# HTML Dashboard
@app.route('/', methods=['GET'])
def dashboard():
    return render_template('dashboard.html')

if __name__ == '__main__':
    print("Starting Odds Analyzer API on http://localhost:5000")
    print("POST to /api/analyze-bet with: {'bet_amount': 100, 'decimal_odds': 2.10}")
    app.run(debug=True, port=5000)
