from database import connect, get_all_students, update_positions, update_subject_positions

def generate_report():
    print("\n--- Generate Report Cards ---")
    update_positions()
    update_subject_positions()

    conn = connect()
    cursor = conn.cursor()
    students = get_all_students()

    for student_id, name in students:
        cursor.execute("""
            SELECT subject, class_score, exam_score, total, grade, remark, average, position, subject_position
            FROM results WHERE student_id = ?
        """, (student_id,))
        results = cursor.fetchall()

        if results:
            avg = results[0][6]
            overall_position = results[0][7]

            print(f"\nReport Card for {name} ({student_id})")
            print(f"Overall Position: {overall_position}")
            print("-"*90)
            print(f"{'Subject':15} {'Class':5} {'Exam':5} {'Total':6} {'Grade':5} {'Remark':12} {'Sub Pos'}")
            print("-"*90)
            for row in results:
                subject, class_score, exam_score, total, grade, remark, _, _, sub_pos = row
                print(f"{subject:15} {class_score:5} {exam_score:5} {total:6} {grade:5} {remark:12} {sub_pos}")
            print("-"*90)
            print(f"Average Score: {avg:.2f}")

    conn.close()