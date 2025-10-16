from datetime import date, timedelta

def create_weekly_calendar():
    # Start on a Monday (arbitrary)
    start_date = date.today()
    # Align to Monday (weekday() -> Monday=0, Sunday=6)
    start_date -= timedelta(days=start_date.weekday())

    # Create 52 weeks (each week = list of 7 days)
    weeks = []
    for week_num in range(1, 53):
        week = [start_date + timedelta(days=i) for i in range(7)]
        weeks.append(week)
        start_date += timedelta(days=7)

    # Print the weeks
    for i, week in enumerate(weeks, start=1):
        print(f"Week {i}: ", end="")
        print(", ".join(day.strftime("%a %Y-%m-%d") for day in week))

create_weekly_calendar()