"""
Flask web application for Behavioral Habit Pattern Miner
Allows users to manually input their activities and get analysis
"""
from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime
from pattern_analyzer import PatternAnalyzer
from schedule_recommender import ScheduleRecommender

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

ACTIVITIES_FILE = 'user_activities.json'

def load_activities():
    """Load activities from file or return empty list"""
    if os.path.exists(ACTIVITIES_FILE):
        with open(ACTIVITIES_FILE, 'r') as f:
            return json.load(f)
    return []

def save_activities(activities):
    """Save activities to file"""
    with open(ACTIVITIES_FILE, 'w') as f:
        json.dump(activities, f, indent=2)

def get_next_activity_id():
    """Get the next activity ID"""
    activities = load_activities()
    if not activities:
        return 1
    return max(int(a.get('id', 0)) for a in activities) + 1

@app.route('/')
def index():
    """Home page with activity input form"""
    activities = load_activities()
    return render_template('index.html', activity_count=len(activities))

@app.route('/api/activities', methods=['GET'])
def get_activities():
    """Get all activities"""
    activities = load_activities()
    return jsonify(activities)

@app.route('/api/activities', methods=['POST'])
def add_activity():
    """Add a new activity"""
    try:
        data = request.json
        activities = load_activities()
        
        # Create new activity entry
        new_activity = {
            'id': str(get_next_activity_id()),
            'timestamp': data.get('timestamp', datetime.now().isoformat()),
            'date': data.get('date'),
            'day_of_week': data.get('day_of_week'),
            'hour': int(data.get('hour', 0)),
            'activity_type': data.get('activity_type'),
            'duration_minutes': int(data.get('duration_minutes', 0)),
            'productivity_score': float(data.get('productivity_score', 5)),
            'energy_level': data.get('energy_level')
        }
        
        activities.append(new_activity)
        save_activities(activities)
        
        return jsonify({
            'success': True,
            'message': 'Activity logged successfully!',
            'activity_count': len(activities)
        }), 201
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/activities/<activity_id>', methods=['DELETE'])
def delete_activity(activity_id):
    """Delete an activity"""
    try:
        activities = load_activities()
        activities = [a for a in activities if a.get('id') != activity_id]
        save_activities(activities)
        
        return jsonify({
            'success': True,
            'message': 'Activity deleted successfully!'
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/analysis', methods=['GET'])
def get_analysis():
    """Generate analysis from user activities"""
    try:
        activities = load_activities()
        
        if len(activities) < 5:
            return jsonify({
                'success': False,
                'error': 'Need at least 5 activities to generate analysis. You have ' + str(len(activities))
            }), 400
        
        # Save activities to temp file for analyzer
        temp_file = 'temp_activities.json'
        with open(temp_file, 'w') as f:
            json.dump(activities, f)
        
        # Analyze
        analyzer = PatternAnalyzer(temp_file)
        analysis = analyzer.generate_full_report()
        
        # Generate recommendations
        with open('temp_analysis.json', 'w') as f:
            json.dump(analysis, f)
        
        recommender = ScheduleRecommender('temp_analysis.json')
        recommendations = recommender.generate_comprehensive_recommendations()
        
        # Clean up temp files
        if os.path.exists(temp_file):
            os.remove(temp_file)
        if os.path.exists('temp_analysis.json'):
            os.remove('temp_analysis.json')
        
        return jsonify({
            'success': True,
            'analysis': analysis,
            'recommendations': recommendations
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/export', methods=['GET'])
def export_data():
    """Export all data as JSON"""
    activities = load_activities()
    return jsonify(activities)

@app.route('/dashboard')
def dashboard():
    """Dashboard view with analysis"""
    activities = load_activities()
    
    if len(activities) < 5:
        return '''
        <h2>Not Enough Data</h2>
        <p>Need at least 5 activities logged to generate analysis. Current: ''' + str(len(activities)) + '''</p>
        <a href="/">Log more activities</a>
        ''', 400
    
    return render_template('dashboard.html')

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🎯 Behavioral Habit Pattern Miner - Web Interface")
    print("="*60)
    print("\n✅ Starting server...")
    print("📱 Open your browser: http://localhost:5000")
    print("📊 Log activities and get real-time analysis")
    print("\n" + "="*60 + "\n")
    
    app.run(debug=True, port=5000)
