"""
Main orchestrator for Behavioral Habit Pattern Miner
Generates 30-day activity logs, analyzes patterns, and creates recommendations
"""
import os
import json
from activity_logger import generate_activity_logs
from pattern_analyzer import PatternAnalyzer
from schedule_recommender import ScheduleRecommender
from report_generator import generate_html_report


def main():
    """Main workflow orchestrator"""
    
    print("\n" + "="*70)
    print("BEHAVIORAL HABIT PATTERN MINER")
    print("30-Day Productivity Analysis & Schedule Optimization")
    print("="*70)
    
    # Step 1: Generate activity logs
    print("\n[Step 1/4] Generating 30-day activity logs...")
    activity_logs = generate_activity_logs(days=30, output_file='activity_logs.json')
    print(f"✓ Generated {len(activity_logs)} activity records\n")
    
    # Step 2: Analyze patterns
    print("[Step 2/4] Analyzing productivity patterns...")
    analyzer = PatternAnalyzer('activity_logs.json')
    analysis_report = analyzer.save_report('pattern_analysis.json')
    print("✓ Pattern analysis complete\n")
    
    # Display key insights
    print("📊 QUICK INSIGHTS:")
    peak_hour = analysis_report['peak_hours'][0]
    print(f"  • Peak productivity: {peak_hour['hour']} ({peak_hour['avg_productivity']}/10)")
    
    daily_data = analysis_report['daily_patterns']
    best_day = max(daily_data.items(), key=lambda x: x[1]['avg_productivity'])
    worst_day = min(daily_data.items(), key=lambda x: x[1]['avg_productivity'])
    print(f"  • Best day: {best_day[0]} ({best_day[1]['avg_productivity']}/10)")
    print(f"  • Challenging day: {worst_day[0]} ({worst_day[1]['avg_productivity']}/10)")
    
    activity_eff = analysis_report['activity_effectiveness']
    best_activity = max(activity_eff.items(), key=lambda x: x[1]['avg_productivity'])
    print(f"  • Most productive activity: {best_activity[0]} ({best_activity[1]['avg_productivity']}/10)\n")
    
    # Step 3: Generate recommendations
    print("[Step 3/4] Generating schedule recommendations...")
    recommender = ScheduleRecommender('pattern_analysis.json')
    recommendations = recommender.save_recommendations('schedule_recommendations.json')
    print("✓ Generated 6 key recommendations\n")
    
    # Step 4: Create HTML report
    print("[Step 4/4] Generating comprehensive HTML report...")
    html_report_path = generate_html_report(
        activity_logs,
        analysis_report,
        recommendations
    )
    print(f"✓ HTML report generated: {html_report_path}\n")
    
    # Summary
    print("="*70)
    print("✅ ANALYSIS COMPLETE")
    print("="*70)
    print("\n📁 Generated Files:")
    print("  1. activity_logs.json - Raw 30-day activity data")
    print("  2. pattern_analysis.json - Detailed pattern analysis")
    print("  3. schedule_recommendations.json - Optimization recommendations")
    print(f"  4. {html_report_path} - Interactive HTML report")
    
    print("\n🚀 NEXT STEPS:")
    print("  1. Review the HTML report for visual insights")
    print("  2. Prioritize recommendations from the report")
    print("  3. Implement Week 1 changes (Deep Work + Meetings)")
    print("  4. Track changes for 2 weeks and reassess")
    
    return {
        'activity_logs_file': 'activity_logs.json',
        'analysis_file': 'pattern_analysis.json',
        'recommendations_file': 'schedule_recommendations.json',
        'report_file': html_report_path
    }


if __name__ == '__main__':
    results = main()
