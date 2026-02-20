"""
Analyze activity logs to detect productivity patterns
"""
import json
import statistics
from datetime import datetime
from collections import defaultdict
from typing import Dict, List, Any


class PatternAnalyzer:
    """Analyze user activity logs to detect productivity patterns"""
    
    def __init__(self, logs_file='activity_logs.json'):
        self.logs = self._load_logs(logs_file)
        self.patterns = {}
        
    def _load_logs(self, file_path: str) -> List[Dict]:
        """Load activity logs from JSON file"""
        with open(file_path, 'r') as f:
            return json.load(f)
    
    def analyze_hourly_productivity(self) -> Dict[int, Dict[str, Any]]:
        """
        Analyze productivity metrics by hour of day
        Returns: {hour: {avg_score, count, activities, avg_duration, energy_levels}}
        """
        hourly_data = defaultdict(lambda: {
            'productivity_scores': [],
            'activities': [],
            'durations': [],
            'energy_levels': defaultdict(int),
            'activity_types': defaultdict(int)
        })
        
        for log in self.logs:
            hour = log['hour']
            hourly_data[hour]['productivity_scores'].append(log['productivity_score'])
            hourly_data[hour]['activities'].append(log['activity_type'])
            hourly_data[hour]['durations'].append(log['duration_minutes'])
            hourly_data[hour]['energy_levels'][log['energy_level']] += 1
            hourly_data[hour]['activity_types'][log['activity_type']] += 1
        
        # Convert to aggregated format
        result = {}
        for hour, data in hourly_data.items():
            if data['productivity_scores']:
                result[hour] = {
                    'avg_productivity': round(statistics.mean(data['productivity_scores']), 2),
                    'max_productivity': round(max(data['productivity_scores']), 2),
                    'activity_count': len(data['productivity_scores']),
                    'avg_duration': round(statistics.mean(data['durations']), 1),
                    'dominant_activity': max(data['activity_types'], key=data['activity_types'].get),
                    'dominant_energy': max(data['energy_levels'], key=data['energy_levels'].get),
                    'activity_distribution': dict(data['activity_types'])
                }
        
        return dict(sorted(result.items()))
    
    def analyze_daily_patterns(self) -> Dict[str, Dict[str, Any]]:
        """
        Analyze productivity patterns by day of week
        Returns: {day: {avg_score, total_duration, activity_summary}}
        """
        daily_data = defaultdict(lambda: {
            'productivity_scores': [],
            'durations': [],
            'activity_types': defaultdict(int),
            'activity_count': 0
        })
        
        for log in self.logs:
            day = log['day_of_week']
            daily_data[day]['productivity_scores'].append(log['productivity_score'])
            daily_data[day]['durations'].append(log['duration_minutes'])
            daily_data[day]['activity_types'][log['activity_type']] += 1
            daily_data[day]['activity_count'] += 1
        
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        result = {}
        
        for day in day_order:
            if day in daily_data:
                data = daily_data[day]
                if data['productivity_scores']:
                    result[day] = {
                        'avg_productivity': round(statistics.mean(data['productivity_scores']), 2),
                        'total_work_minutes': int(sum(data['durations'])),
                        'activity_count': data['activity_count'],
                        'avg_session_duration': round(statistics.mean(data['durations']), 1),
                        'productivity_std_dev': round(statistics.stdev(data['productivity_scores']), 2) if len(data['productivity_scores']) > 1 else 0,
                        'activity_breakdown': dict(data['activity_types'])
                    }
        
        return result
    
    def identify_peak_hours(self, top_n=5) -> List[Dict[str, Any]]:
        """
        Identify peak productivity hours
        """
        hourly = self.analyze_hourly_productivity()
        ranked = sorted(
            hourly.items(),
            key=lambda x: x[1]['avg_productivity'],
            reverse=True
        )[:top_n]
        
        return [
            {
                'hour': f"{hour:02d}:00 - {hour+1:02d}:00",
                'avg_productivity': score['avg_productivity'],
                'activity_count': score['activity_count'],
                'dominant_activity': score['dominant_activity']
            }
            for hour, score in ranked
        ]
    
    def identify_slump_hours(self, bottom_n=5) -> List[Dict[str, Any]]:
        """
        Identify hours with lowest productivity (excluding breaks and meetings)
        """
        hourly = self.analyze_hourly_productivity()
        
        # Filter out non-work activities
        filtered = {
            h: s for h, s in hourly.items()
            if s['dominant_activity'] not in ['Break', 'Meeting']
        }
        
        ranked = sorted(
            filtered.items(),
            key=lambda x: x[1]['avg_productivity']
        )[:bottom_n]
        
        return [
            {
                'hour': f"{hour:02d}:00 - {hour+1:02d}:00",
                'avg_productivity': score['avg_productivity'],
                'activity_count': score['activity_count'],
                'dominant_activity': score['dominant_activity']
            }
            for hour, score in ranked
        ]
    
    def analyze_activity_effectiveness(self) -> Dict[str, Dict[str, Any]]:
        """
        Analyze productivity by activity type
        """
        activity_data = defaultdict(lambda: {
            'productivity_scores': [],
            'durations': [],
            'frequency': 0,
            'energy_levels': defaultdict(int)
        })
        
        for log in self.logs:
            activity = log['activity_type']
            activity_data[activity]['productivity_scores'].append(log['productivity_score'])
            activity_data[activity]['durations'].append(log['duration_minutes'])
            activity_data[activity]['frequency'] += 1
            activity_data[activity]['energy_levels'][log['energy_level']] += 1
        
        result = {}
        for activity, data in activity_data.items():
            result[activity] = {
                'avg_productivity': round(statistics.mean(data['productivity_scores']), 2),
                'max_productivity': round(max(data['productivity_scores']), 2),
                'min_productivity': round(min(data['productivity_scores']), 2),
                'avg_duration': round(statistics.mean(data['durations']), 1),
                'frequency': data['frequency'],
                'total_time_minutes': int(sum(data['durations'])),
                'preferred_energy_level': max(data['energy_levels'], key=data['energy_levels'].get)
            }
        
        return dict(sorted(result.items(), key=lambda x: x[1]['avg_productivity'], reverse=True))
    
    def generate_full_report(self) -> Dict[str, Any]:
        """Generate comprehensive analysis report"""
        return {
            'hourly_productivity': self.analyze_hourly_productivity(),
            'daily_patterns': self.analyze_daily_patterns(),
            'peak_hours': self.identify_peak_hours(),
            'slump_hours': self.identify_slump_hours(),
            'activity_effectiveness': self.analyze_activity_effectiveness()
        }
    
    def save_report(self, output_file='pattern_analysis.json'):
        """Save analysis report to JSON file"""
        report = self.generate_full_report()
        with open(output_file, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"Analysis report saved to {output_file}")
        return report


if __name__ == '__main__':
    analyzer = PatternAnalyzer()
    report = analyzer.save_report()
    
    print("\n" + "="*70)
    print("PATTERN ANALYSIS SUMMARY")
    print("="*70)
    
    print("\n📊 PEAK PRODUCTIVITY HOURS:")
    for peak in report['peak_hours']:
        print(f"  {peak['hour']}: {peak['avg_productivity']}/10 ({peak['dominant_activity']})")
    
    print("\n⚠️  LOW PRODUCTIVITY HOURS:")
    for slump in report['slump_hours']:
        print(f"  {slump['hour']}: {slump['avg_productivity']}/10 ({slump['dominant_activity']})")
    
    print("\n📈 DAY-BY-DAY ANALYSIS:")
    for day, metrics in report['daily_patterns'].items():
        print(f"  {day}: {metrics['avg_productivity']}/10 productivity, {metrics['total_work_minutes']} min")
    
    print("\n🎯 ACTIVITY EFFECTIVENESS:")
    for activity, metrics in report['activity_effectiveness'].items():
        print(f"  {activity}: {metrics['avg_productivity']}/10 ({metrics['frequency']} sessions)")
