from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from database import connect, get_all_students, update_positions, update_subject_positions

def generate_pdf_reports():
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

            filename = f"{student_id}_report.pdf"
            c = canvas.Canvas(filename, pagesize=A4)
            width, height = A4

            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(width/2, height - 50, "School Report Card")
            c.setFont("Helvetica", 12)
            c.drawString(50, height - 90, f"Student Name: {name}")
            c.drawString(50, height - 110, f"Student ID: {student_id}")
            c.drawString(50, height - 130, f"Overall Position: {overall_position}")
            c.drawString(50, height - 150, f"Average Score: {avg:.2f}")

            y = height - 180
            c.drawString(50, y, "Subject")
            c.drawString(150, y, "Class")
            c.drawString(200, y, "Exam")
            c.drawString(250, y, "Total")
            c.drawString(300, y, "Grade")
            c.drawString(350, y, "Remark")
            c.drawString(450, y, "Sub Pos")
            y -= 20

            for row in results:
                subject, class_score, exam_score, total, grade, remark, _, _, sub_pos = row
                c.drawString(50, y, subject)
                c.drawString(150, y, str(class_score))
                c.drawString(200, y, str(exam_score))
                c.drawString(250, y, str(total))
                c.drawString(300, y, grade)
                c.drawString(350, y, remark)
                c.drawString(450, y, str(sub_pos))
                y -= 20
                if y < 50:
                    c.showPage()
                    y = height - 50

            c.save()
            print(f"PDF report generated: {filename}")

    conn.close()