# leetcode_tracker.py
import json
from datetime import datetime

# Load existing data
try:
    with open('problems.json', 'r') as f:
        problems = json.load(f)
except FileNotFoundError:
    problems = []

def add_problem():
    problem_no = input("Problem number: ")
    difficulty = input("Difficulty (Easy/Medium/Hard): ")
    topic = input("Topic (Array/String/DP/etc): ")
    
    problems.append({
        'number': problem_no,
        'difficulty': difficulty,
        'topic': topic,
        'date': str(datetime.now().date())
    })
    
    with open('problems.json', 'w') as f:
        json.dump(problems, f)
    
    print(f"✅ Problem {problem_no} added!")

def show_stats():
    if not problems:
        print("No problems solved yet!")
        return
    
    total = len(problems)
    easy = len([p for p in problems if p['difficulty'] == 'Easy'])
    medium = len([p for p in problems if p['difficulty'] == 'Medium'])
    hard = len([p for p in problems if p['difficulty'] == 'Hard'])
    
    print(f"\n📊 Your Stats:")
    print(f"Total Problems Solved: {total}")
    print(f"Easy: {easy} | Medium: {medium} | Hard: {hard}")
    
    # Topic breakdown
    topics = {}
    for p in problems:
        topics[p['topic']] = topics.get(p['topic'], 0) + 1
    
    print(f"\n📚 By Topic:")
    for topic, count in topics.items():
        print(f"{topic}: {count}")

# Main menu
while True:
    print("\n1. Add Problem")
    print("2. Show Stats")
    print("3. Exit")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        add_problem()
    elif choice == '2':
        show_stats()
    elif choice == '3':
        break