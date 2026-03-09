from utils import grading, average
from database import connect, create_results_table

subjects = [
    "English", "Mathematics", "Computing", "Science",
    "History", "Creative Art", "OWOP", "RME", "Nzema", "French"
]

def enter_scores():
    print("\n--- Enter Scores ---")
    student_id = input("Enter Student ID: ")
    create_results_table()
    conn = connect()
    cursor = conn.cursor()
    total_scores = []

    for subject in subjects:
        class_score = float(input(f"{subject} Class Score: "))
        exam_score = float(input(f"{subject} Exam Score: "))
        total = class_score + exam_score
        grade, remark = grading(total)
        total_scores.append(total)

        cursor.execute("""
            INSERT OR REPLACE INTO results
            (student_id, subject, class_score, exam_score, total, grade, remark)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (student_id, subject, class_score, exam_score, total, grade, remark))

    avg = average(total_scores)
    cursor.execute("UPDATE results SET average = ? WHERE student_id = ?", (avg, student_id))
    conn.commit()
    conn.close()
    print(f"Scores entered and saved for {student_id} successfully!")