import random

# Subjects and faculty mapping
subjects = {
    "DBMS": "Prof. Sharma",
    "Python": "Prof. Reddy",
    "Mathematics": "Prof. Kumar",
    "Operating Systems": "Prof. Mehta",
    "Computer Networks": "Prof. Singh"
}

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

time_slots = [
    "9:00 - 10:00",
    "10:00 - 11:00",
    "11:15 - 12:15",
    "1:00 - 2:00",
    "2:00 - 3:00"
]

rooms = ["Room 101", "Room 102", "Room 103"]

# Generate timetable
timetable = {}

for day in days:
    timetable[day] = []

    used_subjects = []

    for slot in time_slots:

        available_subjects = [
            sub for sub in subjects.keys()
            if sub not in used_subjects
        ]

        if not available_subjects:
            used_subjects = []
            available_subjects = list(subjects.keys())

        subject = random.choice(available_subjects)
        used_subjects.append(subject)

        faculty = subjects[subject]
        room = random.choice(rooms)

        timetable[day].append({
            "Time": slot,
            "Subject": subject,
            "Faculty": faculty,
            "Room": room
        })

# Display timetable
print("\n===== UNIVERSITY TIME TABLE =====\n")

for day, schedule in timetable.items():
    print(f"\n{day}")
    print("-" * 60)

    for lecture in schedule:
        print(
            f"{lecture['Time']} | "
            f"{lecture['Subject']} | "
            f"{lecture['Faculty']} | "
            f"{lecture['Room']}"
        )