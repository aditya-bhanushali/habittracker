"""
Generate comprehensive HTML report with visualizations
"""
import json
from datetime import datetime
from typing import Dict, List, Any


def generate_html_report(activity_logs: List[Dict], 
                        analysis: Dict[str, Any],
                        recommendations: Dict[str, Any],
                        output_file: str = 'productivity_report.html') -> str:
    """
    Generate comprehensive HTML report with charts and insights
    """
    
    # Prepare data for charts
    hourly_data = analysis['hourly_productivity']
    daily_data = analysis['daily_patterns']
    activity_eff = analysis['activity_effectiveness']
    peak_hours = analysis['peak_hours']
    slump_hours = analysis['slump_hours']
    
    # Create hourly productivity chart data
    hours = sorted([int(h) for h in hourly_data.keys()])
    hourly_scores = [hourly_data.get(str(h), {}).get('avg_productivity', 0) for h in hours]
    hourly_activities = [hourly_data.get(str(h), {}).get('dominant_activity', 'N/A') for h in hours]
    
    # Create daily productivity chart data
    days_list = list(daily_data.keys())
    daily_scores = [daily_data[d]['avg_productivity'] for d in days_list]
    daily_work_mins = [daily_data[d]['total_work_minutes'] for d in days_list]
    
    # Create activity effectiveness chart data
    activities = list(activity_eff.keys())
    activity_scores = [activity_eff[a]['avg_productivity'] for a in activities]
    activity_freq = [activity_eff[a]['frequency'] for a in activities]
    
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Productivity Pattern Analysis Report</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px 30px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header p {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .header .timestamp {{
            font-size: 0.9em;
            margin-top: 15px;
            opacity: 0.8;
        }}
        
        .content {{
            padding: 40px;
        }}
        
        .section {{
            margin-bottom: 50px;
        }}
        
        .section-title {{
            font-size: 1.8em;
            color: #667eea;
            margin-bottom: 25px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
        }}
        
        .grid-2 {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin-bottom: 30px;
        }}
        
        .grid-3 {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .chart-container {{
            position: relative;
            height: 400px;
            background: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 20px;
        }}
        
        .chart-container.small {{
            height: 300px;
        }}
        
        .card {{
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 25px;
            border-radius: 10px;
            margin-bottom: 20px;
            border-left: 5px solid #667eea;
        }}
        
        .card.success {{
            border-left-color: #2ecc71;
            background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        }}
        
        .card.warning {{
            border-left-color: #f39c12;
            background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
        }}
        
        .card.danger {{
            border-left-color: #e74c3c;
            background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
        }}
        
        .card h3 {{
            color: #333;
            margin-bottom: 10px;
            font-size: 1.2em;
        }}
        
        .card p {{
            color: #555;
            line-height: 1.6;
        }}
        
        .metric {{
            text-align: center;
            padding: 20px;
            background: white;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        
        .metric .value {{
            font-size: 2.5em;
            font-weight: bold;
            color: #667eea;
            margin-bottom: 5px;
        }}
        
        .metric .label {{
            color: #666;
            font-size: 0.95em;
        }}
        
        .recommendation {{
            background: white;
            border: 2px solid #667eea;
            border-radius: 10px;
            padding: 25px;
            margin-bottom: 20px;
        }}
        
        .recommendation h4 {{
            color: #667eea;
            margin-bottom: 15px;
            font-size: 1.3em;
        }}
        
        .recommendation .strategy {{
            background: #f0f4ff;
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
            border-left: 4px solid #667eea;
        }}
        
        .recommendation .strategy strong {{
            color: #667eea;
        }}
        
        .recommendation .impact {{
            background: #f0fff4;
            padding: 15px;
            border-radius: 5px;
            margin-top: 10px;
            border-left: 4px solid #2ecc71;
        }}
        
        .recommendation .impact strong {{
            color: #2ecc71;
        }}
        
        .time-slot {{
            background: #f0f4ff;
            padding: 10px 15px;
            border-radius: 5px;
            margin: 5px 0;
            display: inline-block;
            margin-right: 10px;
        }}
        
        .list-item {{
            padding: 12px;
            margin: 8px 0;
            background: white;
            border-left: 4px solid #667eea;
            border-radius: 3px;
        }}
        
        .footer {{
            background: #f8f9fa;
            padding: 30px;
            text-align: center;
            color: #666;
            border-top: 1px solid #e0e0e0;
        }}
        
        @media (max-width: 768px) {{
            .grid-2, .grid-3 {{
                grid-template-columns: 1fr;
            }}
            
            .header h1 {{
                font-size: 1.8em;
            }}
            
            .content {{
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎯 Behavioral Habit Pattern Analysis</h1>
            <p>30-Day Productivity Insights & Schedule Optimization</p>
            <div class="timestamp">Generated on {datetime.now().strftime('%B %d, %Y at %H:%M:%S')}</div>
        </div>
        
        <div class="content">
            <!-- Executive Summary -->
            <div class="section">
                <h2 class="section-title">📊 Executive Summary</h2>
                <div class="grid-3">
                    <div class="metric">
                        <div class="value">{len(activity_logs)}</div>
                        <div class="label">Activities Logged</div>
                    </div>
                    <div class="metric">
                        <div class="value">{len(daily_data)}</div>
                        <div class="label">Days Analyzed</div>
                    </div>
                    <div class="metric">
                        <div class="value">{round(sum([daily_work_mins[i] for i in range(len(daily_data))]) / len(daily_data), 0):.0f}</div>
                        <div class="label">Avg Daily Work (min)</div>
                    </div>
                </div>
            </div>
            
            <!-- Hourly Productivity Analysis -->
            <div class="section">
                <h2 class="section-title">⏰ Hourly Productivity Analysis</h2>
                
                <div class="chart-container">
                    <canvas id="hourlyChart"></canvas>
                </div>
                
                <div class="grid-2">
                    <div>
                        <h3 style="color: #667eea; margin-bottom: 15px;">🚀 Peak Productivity Hours</h3>
                        <div class="card success">
                            {''.join(f'<div class="list-item">{peak["hour"]}: <strong>{peak["avg_productivity"]}/10</strong> ({peak["dominant_activity"]})</div>' for peak in peak_hours)}
                        </div>
                    </div>
                    <div>
                        <h3 style="color: #e74c3c; margin-bottom: 15px;">⚠️ Low Productivity Hours</h3>
                        <div class="card danger">
                            {''.join(f'<div class="list-item">{slump["hour"]}: <strong>{slump["avg_productivity"]}/10</strong> ({slump["dominant_activity"]})</div>' for slump in slump_hours)}
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Daily Patterns -->
            <div class="section">
                <h2 class="section-title">📅 Daily Pattern Analysis</h2>
                
                <div class="chart-container">
                    <canvas id="dailyChart"></canvas>
                </div>
                
                <div class="grid-2">
                    <div>
                        <h3 style="color: #667eea; margin-bottom: 15px;">Daily Breakdown</h3>
                        {''.join(f'<div class="card"><h3>{day}</h3><p><strong>Productivity:</strong> {daily_data[day]["avg_productivity"]}/10</p><p><strong>Work Time:</strong> {daily_data[day]["total_work_minutes"]} mins</p><p><strong>Sessions:</strong> {daily_data[day]["activity_count"]}</p></div>' for day in days_list)}
                    </div>
                    <div>
                        <h3 style="color: #667eea; margin-bottom: 15px;">Activity Distribution</h3>
                        <div class="chart-container small">
                            <canvas id="activityChart"></canvas>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Activity Effectiveness -->
            <div class="section">
                <h2 class="section-title">🎯 Activity Effectiveness Analysis</h2>
                
                <div class="chart-container">
                    <canvas id="activityEffectiveChart"></canvas>
                </div>
                
                <div style="margin-top: 25px;">
                    <h3 style="color: #667eea; margin-bottom: 15px;">Activity Metrics</h3>
                    {''.join(f'<div class="card"><h3>{activity}</h3><p><strong>Avg Productivity:</strong> {activity_eff[activity]["avg_productivity"]}/10</p><p><strong>Frequency:</strong> {activity_eff[activity]["frequency"]} sessions ({activity_eff[activity]["total_time_minutes"]} min)</p><p><strong>Preferred Energy:</strong> {activity_eff[activity]["preferred_energy_level"]}</p></div>' for activity in activities)}
                </div>
            </div>
            
            <!-- Recommendations -->
            <div class="section">
                <h2 class="section-title">💡 Schedule Optimization Recommendations</h2>
                
                {''.join(f'''
                <div class="recommendation">
                    <h4>{i}. {rec["type"]}</h4>
                    <div class="strategy">
                        <strong>Strategy:</strong> {rec.get("strategy", "Implement optimization strategy")}
                    </div>
                    <div class="strategy">
                        <strong>Reasoning:</strong> {rec.get("reasoning", "Based on behavioral patterns analysis")}
                    </div>
                    {f'<div class="strategy"><strong>Key Windows:</strong> {", ".join(rec.get("optimal_hours", rec.get("recommended_break_hours", rec.get("meeting_windows", []))))}</div>' if rec.get("optimal_hours") or rec.get("recommended_break_hours") or rec.get("meeting_windows") else ''}
                    <div class="impact">
                        <strong>Expected Impact:</strong> {rec.get("expected_impact", "Significant productivity improvement")}
                    </div>
                </div>
                ''' for i, rec in enumerate(recommendations['recommendations'], 1))}
            </div>
            
            <!-- Implementation Timeline -->
            <div class="section">
                <h2 class="section-title">📋 Implementation Timeline</h2>
                
                <div class="grid-2">
                    {''.join(f'<div class="card"><h3>{week.replace("_", " ").title()}</h3><p>{action}</p></div>' for week, action in recommendations["summary"]["implementation_timeline"].items())}
                </div>
            </div>
            
            <!-- Key Insights -->
            <div class="section">
                <h2 class="section-title">✨ Key Insights & Action Items</h2>
                
                <div class="card success">
                    <h3>✅ Strengths</h3>
                    <div class="list-item">Strong peak productivity during {peak_hours[0]['hour']} with {peak_hours[0]['avg_productivity']}/10 score</div>
                    <div class="list-item">Consistent deep work capability - {activity_eff.get('Deep Work', {}).get('frequency', 0)} deep work sessions logged</div>
                    <div class="list-item">Clear daily and weekly patterns identified for optimization</div>
                </div>
                
                <div class="card warning">
                    <h3>⚠️ Improvement Areas</h3>
                    <div class="list-item">Afternoon slump detected around {slump_hours[0]['hour']} (avg {slump_hours[0]['avg_productivity']}/10)</div>
                    <div class="list-item">Meeting interruptions fragmenting deep work blocks</div>
                    <div class="list-item">Inconsistent break patterns reducing overall productivity</div>
                </div>
                
                <div class="card success">
                    <h3>🎯 Priority Actions</h3>
                    <div class="list-item"><strong>Priority 1:</strong> Block 2-3 hour deep work sessions during {peak_hours[0]['hour']}-{peak_hours[2]['hour']} window</div>
                    <div class="list-item"><strong>Priority 2:</strong> Consolidate all meetings to 1-2 predefined slots per day</div>
                    <div class="list-item"><strong>Priority 3:</strong> Schedule preventive breaks at energy dip points</div>
                    <div class="list-item"><strong>Priority 4:</strong> Enable focus mode/distraction prevention during peak hours</div>
                </div>
            </div>
        </div>
        
        <div class="footer">
            <p>📊 Behavioral Habit Pattern Miner v1.0</p>
            <p>Analysis Period: 30 days | Activities Analyzed: {len(activity_logs)}</p>
            <p style="margin-top: 15px; font-size: 0.9em; color: #999;">This report provides data-driven insights for schedule optimization. Results are based on logged behavioral patterns.</p>
        </div>
    </div>
    
    <script>
        // Hourly Productivity Chart
        const hourlyCtx = document.getElementById('hourlyChart').getContext('2d');
        new Chart(hourlyCtx, {{
            type: 'line',
            data: {{
                labels: {json.dumps([f"{h:02d}:00" for h in hours])},
                datasets: [{{
                    label: 'Average Productivity Score',
                    data: {json.dumps(hourly_scores)},
                    borderColor: '#667eea',
                    backgroundColor: 'rgba(102, 126, 234, 0.1)',
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4,
                    pointBackgroundColor: '#667eea',
                    pointBorderColor: '#fff',
                    pointBorderWidth: 2,
                    pointRadius: 5,
                    pointHoverRadius: 7
                }}]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: false,
                plugins: {{
                    legend: {{
                        display: true,
                        position: 'top',
                    }},
                    title: {{
                        display: true,
                        text: 'Productivity by Hour of Day'
                    }}
                }},
                scales: {{
                    y: {{
                        beginAtZero: true,
                        max: 10,
                        ticks: {{
                            callback: function(value) {{
                                return value + '/10';
                            }}
                        }}
                    }}
                }}
            }}
        }});
        
        // Daily Productivity Chart
        const dailyCtx = document.getElementById('dailyChart').getContext('2d');
        new Chart(dailyCtx, {{
            type: 'bar',
            data: {{
                labels: {json.dumps(days_list)},
                datasets: [{{
                    label: 'Average Productivity (0-10)',
                    data: {json.dumps(daily_scores)},
                    backgroundColor: [
                        'rgba(102, 126, 234, 0.7)',
                        'rgba(118, 75, 162, 0.7)',
                        'rgba(102, 126, 234, 0.8)',
                        'rgba(118, 75, 162, 0.8)',
                        'rgba(102, 126, 234, 0.7)',
                        'rgba(150, 150, 150, 0.5)',
                        'rgba(150, 150, 150, 0.5)'
                    ],
                    borderColor: '#667eea',
                    borderWidth: 2
                }}]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: false,
                plugins: {{
                    title: {{
                        display: true,
                        text: 'Daily Average Productivity'
                    }}
                }},
                scales: {{
                    y: {{
                        beginAtZero: true,
                        max: 10,
                        ticks: {{
                            callback: function(value) {{
                                return value + '/10';
                            }}
                        }}
                    }}
                }}
            }}
        }});
        
        // Activity Effectiveness Chart
        const activityCtx = document.getElementById('activityEffectiveChart').getContext('2d');
        const activityColors = ['rgba(102, 126, 234, 0.7)', 'rgba(118, 75, 162, 0.7)', 'rgba(46, 204, 113, 0.7)', 'rgba(243, 156, 18, 0.7)', 'rgba(231, 76, 60, 0.7)'];
        new Chart(activityCtx, {{
            type: 'bar',
            data: {{
                labels: {json.dumps(activities)},
                datasets: [
                    {{
                        label: 'Average Productivity (0-10)',
                        data: {json.dumps(activity_scores)},
                        backgroundColor: activityColors,
                        borderColor: '#667eea',
                        borderWidth: 2,
                        yAxisID: 'y'
                    }},
                    {{
                        label: 'Frequency (Sessions)',
                        data: {json.dumps(activity_freq)},
                        backgroundColor: 'rgba(100, 100, 100, 0.3)',
                        borderColor: '#666',
                        borderWidth: 1,
                        yAxisID: 'y1'
                    }}
                ]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: false,
                plugins: {{
                    title: {{
                        display: true,
                        text: 'Activity Effectiveness Analysis'
                    }},
                    legend: {{
                        display: true,
                        position: 'top'
                    }}
                }},
                scales: {{
                    y: {{
                        title: {{
                            display: true,
                            text: 'Average Productivity (0-10)'
                        }},
                        position: 'left',
                        max: 10
                    }},
                    y1: {{
                        title: {{
                            display: true,
                            text: 'Frequency (Sessions)'
                        }},
                        position: 'right',
                        grid: {{
                            drawOnChartArea: false
                        }}
                    }}
                }}
            }}
        }});
    </script>
</body>
</html>
"""
    
    # Write HTML file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return output_file


if __name__ == '__main__':
    # Load data files
    with open('activity_logs.json') as f:
        logs = json.load(f)
    with open('pattern_analysis.json') as f:
        analysis = json.load(f)
    with open('schedule_recommendations.json') as f:
        recommendations = json.load(f)
    
    # Generate report
    report_file = generate_html_report(logs, analysis, recommendations)
    print(f"Report generated: {report_file}")
