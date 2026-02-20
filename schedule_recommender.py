"""
Generate schedule recommendations based on identified patterns
"""
import json
from typing import Dict, List, Any
from pattern_analyzer import PatternAnalyzer


class ScheduleRecommender:
    """Generate schedule recommendations based on productivity patterns"""
    
    def __init__(self, analysis_file='pattern_analysis.json'):
        self.analysis = self._load_analysis(analysis_file)
        self.recommendations = []
    
    def _load_analysis(self, file_path: str) -> Dict:
        """Load analysis report"""
        with open(file_path, 'r') as f:
            return json.load(f)
    
    def recommend_deep_work_schedule(self) -> Dict[str, Any]:
        """
        Recommend optimal times for deep work based on peak hours
        """
        hourly = self.analysis['hourly_productivity']
        
        # Find hours with high productivity and deep work dominance
        deep_work_hours = []
        for hour_str, metrics in hourly.items():
            hour = int(hour_str)
            if metrics['dominant_activity'] == 'Deep Work' and metrics['avg_productivity'] >= 8:
                deep_work_hours.append({
                    'hour': hour,
                    'productivity': metrics['avg_productivity'],
                    'consistency': metrics['activity_count']
                })
        
        deep_work_hours.sort(key=lambda x: x['productivity'], reverse=True)
        
        recommendation = {
            'type': 'Deep Work Schedule',
            'optimal_hours': [f"{h['hour']:02d}:00-{h['hour']+1:02d}:00" for h in deep_work_hours[:3]],
            'strategy': 'Block 2-3 hour sessions during peak productivity windows',
            'reasoning': f"Your peak productivity hours show {len(deep_work_hours)} strong candidates",
            'expected_impact': 'Increase deep work output by 20-30%'
        }
        
        return recommendation
    
    def recommend_meeting_consolidation(self) -> Dict[str, Any]:
        """
        Recommend consolidating meetings to specific time slots
        """
        daily = self.analysis['daily_patterns']
        hourly = self.analysis['hourly_productivity']
        
        # Find least productive hours with existing meetings
        low_productivity_hours = []
        for hour_str, metrics in hourly.items():
            hour = int(hour_str)
            if metrics['avg_productivity'] < 6 and metrics['activity_count'] > 0:
                low_productivity_hours.append({
                    'hour': hour,
                    'productivity': metrics['avg_productivity']
                })
        
        low_productivity_hours.sort(key=lambda x: x['productivity'])
        
        # Identify worst days for productivity
        worst_day = min(daily.items(), key=lambda x: x[1]['avg_productivity'])
        
        recommendation = {
            'type': 'Meeting Consolidation',
            'meeting_windows': [f"{h['hour']:02d}:00-{h['hour']+1:02d}:00" for h in low_productivity_hours[:2]],
            'strategy': 'Batch all meetings into 2-3 time slots, preferably 1-2 PM',
            'reasoning': f"These windows have {low_productivity_hours[0]['productivity']}/10 productivity anyway",
            'impact_on_peak_hours': 'Protect 9-11 AM and 2-4 PM from meeting interruptions',
            'expected_impact': 'Free up 2-3 hours of uninterrupted deep work time'
        }
        
        return recommendation
    
    def recommend_break_timing(self) -> Dict[str, Any]:
        """
        Recommend optimal break timing for energy recovery
        """
        hourly = self.analysis['hourly_productivity']
        daily = self.analysis['daily_patterns']
        
        # Find energy dips
        energy_dips = []
        for hour_str, metrics in hourly.items():
            hour = int(hour_str)
            if metrics['avg_productivity'] < 5 and hour > 8 and hour < 17:
                energy_dips.append(hour)
        
        recommendation = {
            'type': 'Break Optimization',
            'recommended_break_hours': [f"{h:02d}:00-{h:02d}:20" for h in sorted(set(energy_dips))[:2]],
            'break_strategy': 'Take 15-20 min breaks when productivity drops below 5/10',
            'reasoning': 'Pre-emptive breaks prevent deeper energy crashes',
            'break_types': [
                'Morning break (10-11 AM): Quick walk or stretch',
                'Afternoon break (3-4 PM): Step outside for 15-20 minutes'
            ],
            'expected_impact': 'Improve overall afternoon productivity by 15-25%'
        }
        
        return recommendation
    
    def recommend_task_batching(self) -> Dict[str, Any]:
        """
        Recommend batching similar tasks by activity type
        """
        activity_eff = self.analysis['activity_effectiveness']
        hourly = self.analysis['hourly_productivity']
        
        # Identify compatible activity combinations
        recommendation = {
            'type': 'Task Batching Strategy',
            'batches': {
                'Communication Block': {
                    'activities': ['Email/Communication'],
                    'best_times': '12:00-12:30 PM, 4:00-4:30 PM',
                    'rationale': 'Low context switch, natural social energy times'
                },
                'Admin Block': {
                    'activities': ['Admin Tasks'],
                    'best_times': '8:00-8:30 AM, 5:00-5:30 PM',
                    'rationale': 'Start or end of day when deep work is less feasible'
                },
                'Deep Work Block': {
                    'activities': ['Deep Work'],
                    'best_times': '9:00 AM-12:00 PM',
                    'rationale': f"Highest productivity: {activity_eff.get('Deep Work', {}).get('avg_productivity', 'N/A')}/10"
                }
            },
            'expected_impact': 'Reduce context switching overhead by 30-40%'
        }
        
        return recommendation
    
    def recommend_weekly_structure(self) -> Dict[str, Any]:
        """
        Recommend optimal weekly structure based on daily patterns
        """
        daily = self.analysis['daily_patterns']
        
        # Rank days by productivity
        ranked_days = sorted(daily.items(), key=lambda x: x[1]['avg_productivity'], reverse=True)
        best_days = [d[0] for d in ranked_days[:2]]
        moderate_days = [d[0] for d in ranked_days[2:4]]
        worst_days = [d[0] for d in ranked_days[4:]]
        
        recommendation = {
            'type': 'Weekly Structure',
            'structure': {
                'high_output_days': {
                    'days': best_days,
                    'focus': 'Schedule critical projects and major deadlines',
                    'strategy': 'Dedicate to most important deliverables'
                },
                'standard_days': {
                    'days': moderate_days,
                    'focus': 'Regular project work and meetings',
                    'strategy': 'Balance deep work with necessary meetings'
                },
                'low_energy_days': {
                    'days': worst_days,
                    'focus': 'Admin, communication, planning',
                    'strategy': 'Save routine and low-stakes work for these days'
                }
            },
            'expected_impact': 'Align work priorities with energy patterns for 25-35% better outcomes'
        }
        
        return recommendation
    
    def recommend_distraction_prevention(self) -> Dict[str, Any]:
        """
        Recommend strategies to minimize distractions during peak hours
        """
        peak_hours = self.analysis['peak_hours']
        
        recommendation = {
            'type': 'Distraction Prevention Protocol',
            'peak_protected_times': [h['hour'] for h in peak_hours[:3]],
            'tactics': [
                'Enable "Do Not Disturb" during peak hours',
                'Close email and chat applications during deep work blocks',
                'Set an out-of-office message for all communication channels',
                'Use website blockers on social media during 9-12 AM window',
                'Schedule all meetings outside peak hours'
            ],
            'enforcement': 'Treat peak hours as "focus time" - same as important meetings',
            'expected_impact': 'Increase deep work output by 35-50%'
        }
        
        return recommendation
    
    def generate_comprehensive_recommendations(self) -> Dict[str, List[Dict]]:
        """
        Generate all recommendations and prioritize them
        """
        all_recommendations = [
            self.recommend_deep_work_schedule(),
            self.recommend_meeting_consolidation(),
            self.recommend_break_timing(),
            self.recommend_task_batching(),
            self.recommend_weekly_structure(),
            self.recommend_distraction_prevention()
        ]
        
        return {
            'recommendations': all_recommendations,
            'summary': {
                'total_recommendations': len(all_recommendations),
                'priority_order': [
                    'Deep Work Schedule (highest impact)',
                    'Meeting Consolidation',
                    'Distraction Prevention',
                    'Task Batching',
                    'Break Timing Optimization',
                    'Weekly Structure'
                ],
                'implementation_timeline': {
                    'week_1': 'Set deep work hours and consolidate meetings',
                    'week_2': 'Enable distraction prevention and task batching',
                    'week_3': 'Optimize break timing and weekly structure',
                    'week_4': 'Monitor and fine-tune based on results'
                }
            }
        }
    
    def save_recommendations(self, output_file='schedule_recommendations.json'):
        """Save recommendations to JSON file"""
        recommendations = self.generate_comprehensive_recommendations()
        with open(output_file, 'w') as f:
            json.dump(recommendations, f, indent=2)
        print(f"Recommendations saved to {output_file}")
        return recommendations


if __name__ == '__main__':
    recommender = ScheduleRecommender()
    result = recommender.save_recommendations()
    
    print("\n" + "="*70)
    print("SCHEDULE OPTIMIZATION RECOMMENDATIONS")
    print("="*70)
    
    print("\n🎯 PRIORITY RECOMMENDATIONS:")
    for i, rec in enumerate(result['recommendations'], 1):
        print(f"\n{i}. {rec['type']}")
        print(f"   Strategy: {rec.get('strategy', 'See details')}")
        print(f"   Expected Impact: {rec.get('expected_impact', 'TBD')}")
    
    print("\n📅 IMPLEMENTATION TIMELINE:")
    for week, action in result['summary']['implementation_timeline'].items():
        print(f"  {week}: {action}")
