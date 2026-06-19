print("=== AEVUM MULTI-DAY DISCIPLINE TRACKER ===")

name = input("Enter your name: ")

days = int(input("How many days do you want to track? "))

scores = []
coding_list = []
study_list = []
workout_list = []
mood_list = []

for day in range(1, days + 1):
    print("\n--- Day", day, "---")

    coding_hours = float(input("How many hours did you code today? "))
    study_hours = float(input("How many hours did you study today? "))
    workout = input("Did you workout today? yes/no: ").lower()
    mood = input("How was your energy today? high/medium/low: ").lower()

    score = 0

    score = score + coding_hours * 20
    score = score + study_hours * 10

    if workout == "yes":
        score = score + 20

    showed_up = coding_hours > 0 or study_hours > 0 or workout == "yes"

    if mood == "low" and showed_up:
        score = score + 10
        print("Low energy, but you still showed up. That counts.")

    if score > 100:
        score = 100

    scores.append(score)
    coding_list.append(coding_hours)
    study_list.append(study_hours)
    workout_list.append(workout)
    mood_list.append(mood)

    print("Discipline Score for Day", day, ":", score)

print("\n=== AEVUM FINAL REPORT ===")
print("Name:", name)
print("Days Tracked:", days)

total_score = sum(scores)
average_score = total_score / days

best_score = max(scores)
lowest_score = min(scores)

best_day = scores.index(best_score) + 1
lowest_day = scores.index(lowest_score) + 1

total_coding = sum(coding_list)
total_study = sum(study_list)

workout_count = workout_list.count("yes")

print("Total Coding Hours:", total_coding)
print("Total Study Hours:", total_study)
print("Workout Days:", workout_count)
print("Average Discipline Score:", average_score)
print("Best Day: Day", best_day, "with score", best_score)
print("Lowest Day: Day", lowest_day, "with score", lowest_score)

print("\n--- RESULT ---")

if average_score >= 80:
    print("Strong consistency. Keep building.")
elif average_score >= 40:
    print("Good enough. The system is active.")
else:
    print("Low output. Reset the system tomorrow.")

print("\nBody. Code. Discipline.")