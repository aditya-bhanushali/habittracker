"""
Generate realistic 30-day user activity logs for pattern analysis
"""
import json
import random
from datetime import datetime, timedelta
import os


def generate_activity_logs(days=30, output_file='activity_logs.json'):
    """
    Generate realistic 30-day user activity logs with various task categories.
    
    Activity types and typical productivity patterns:
    - Deep Work: 2-3 hours, best during morning (9-12) and afternoon (2-5)
    - Meetings: 30-60 min, scattered throughout day
    - Email/Communication: 15-30 min, multiple times per day
    - Admin Tasks: 15-45 min, low energy time
    - Breaks: 10-20 min, distributed throughout
    """
    
    activities = []
    start_date = datetime.now() - timedelta(days=days-1)
    
    # Define realistic activity patterns by hour and day of week
    deep_work_hours = {
        'Monday': [9, 10, 11, 14, 15],
        'Tuesday': [9, 10, 11, 14, 15, 16],
        'Wednesday': [9, 10, 11, 13, 14, 15],
        'Thursday': [10, 11, 14, 15, 16],
        'Friday': [9, 10, 11],
    }
    
    meeting_hours = {
        'Monday': [12, 15, 16],
        'Tuesday': [11, 14, 16],
        'Wednesday': [10, 12, 15],
        'Thursday': [11, 13, 14, 16],
        'Friday': [13, 14, 15],
    }
    
    admin_hours = {
        'Monday': [8, 17, 18],
        'Tuesday': [8, 17],
        'Wednesday': [8, 17, 18],
        'Thursday': [8, 17],
        'Friday': [8, 16, 17],
    }
    
    communicative_hours = {
        'Monday': [9, 12, 13, 16, 17],
        'Tuesday': [9, 12, 13, 17],
        'Wednesday': [9, 12, 16],
        'Thursday': [9, 12, 13, 17],
        'Friday': [10, 12, 14, 15],
    }
    
    activity_types = ['Deep Work', 'Meeting', 'Email/Communication', 'Admin Tasks', 'Break']
    
    for day_offset in range(days):
        current_date = start_date + timedelta(days=day_offset)
        day_name = current_date.strftime('%A')
        
        # Skip weekends randomly or add light activity
        if day_name in ['Saturday', 'Sunday']:
            if random.random() > 0.3:  # 70% chance of no work on weekends
                continue
            # Light weekend activity
            hour = random.choice([10, 11, 14, 15])
            minute = random.randint(0, 59)
            activity_time = current_date.replace(hour=hour, minute=minute)
            activities.append({
                'timestamp': activity_time.isoformat(),
                'date': current_date.strftime('%Y-%m-%d'),
                'day_of_week': day_name,
                'hour': hour,
                'activity_type': 'Deep Work',
                'duration_minutes': random.randint(30, 60),
                'productivity_score': random.uniform(6, 9),
                'energy_level': random.choice(['medium', 'high'])
            })
            continue
        
        # Morning routine (8-9 AM)
        if random.random() > 0.3:
            activities.append({
                'timestamp': current_date.replace(hour=8, minute=random.randint(0, 30)).isoformat(),
                'date': current_date.strftime('%Y-%m-%d'),
                'day_of_week': day_name,
                'hour': 8,
                'activity_type': random.choice(['Admin Tasks', 'Email/Communication']),
                'duration_minutes': random.randint(15, 30),
                'productivity_score': random.uniform(4, 6),
                'energy_level': 'low'
            })
        
        # Add deep work sessions
        deep_work_time = random.randint(2, 4)
        for _ in range(deep_work_time):
            hour = random.choice(deep_work_hours.get(day_name, [10, 11, 14, 15]))
            activities.append({
                'timestamp': current_date.replace(hour=hour, minute=random.randint(0, 59)).isoformat(),
                'date': current_date.strftime('%Y-%m-%d'),
                'day_of_week': day_name,
                'hour': hour,
                'activity_type': 'Deep Work',
                'duration_minutes': random.randint(45, 120),
                'productivity_score': random.uniform(8, 10),
                'energy_level': random.choice(['high', 'very_high'])
            })
        
        # Add meetings
        meeting_count = random.randint(0, 3) if day_name != 'Friday' else random.randint(0, 2)
        for _ in range(meeting_count):
            hour = random.choice(meeting_hours.get(day_name, [14, 15, 16]))
            activities.append({
                'timestamp': current_date.replace(hour=hour, minute=random.randint(0, 30)).isoformat(),
                'date': current_date.strftime('%Y-%m-%d'),
                'day_of_week': day_name,
                'hour': hour,
                'activity_type': 'Meeting',
                'duration_minutes': random.randint(30, 90),
                'productivity_score': random.uniform(5, 8),
                'energy_level': 'medium'
            })
        
        # Add communication
        comm_count = random.randint(1, 3)
        for _ in range(comm_count):
            hour = random.choice(communicative_hours.get(day_name, [12, 13, 16]))
            activities.append({
                'timestamp': current_date.replace(hour=hour, minute=random.randint(0, 59)).isoformat(),
                'date': current_date.strftime('%Y-%m-%d'),
                'day_of_week': day_name,
                'hour': hour,
                'activity_type': 'Email/Communication',
                'duration_minutes': random.randint(15, 45),
                'productivity_score': random.uniform(4, 7),
                'energy_level': 'medium'
            })
        
        # Add admin tasks
        admin_count = random.randint(1, 2)
        for _ in range(admin_count):
            hour = random.choice(admin_hours.get(day_name, [8, 17]))
            activities.append({
                'timestamp': current_date.replace(hour=hour, minute=random.randint(0, 59)).isoformat(),
                'date': current_date.strftime('%Y-%m-%d'),
                'day_of_week': day_name,
                'hour': hour,
                'activity_type': 'Admin Tasks',
                'duration_minutes': random.randint(15, 45),
                'productivity_score': random.uniform(3, 6),
                'energy_level': 'low'
            })
        
        # Add breaks
        break_count = random.randint(2, 4)
        for _ in range(break_count):
            hour = random.randint(9, 17)
            activities.append({
                'timestamp': current_date.replace(hour=hour, minute=random.randint(0, 59)).isoformat(),
                'date': current_date.strftime('%Y-%m-%d'),
                'day_of_week': day_name,
                'hour': hour,
                'activity_type': 'Break',
                'duration_minutes': random.randint(10, 30),
                'productivity_score': 0,
                'energy_level': 'recovering'
            })
    
    # Sort by timestamp
    activities.sort(key=lambda x: x['timestamp'])
    
    # Save to JSON
    with open(output_file, 'w') as f:
        json.dump(activities, f, indent=2)
    
    print(f"Generated {len(activities)} activity records for {days} days")
    print(f"Saved to {output_file}")
    
    return activities


if __name__ == '__main__':
    generate_activity_logs()
