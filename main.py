from student import register_student
from result import enter_scores
from report_generator import generate_report
from pdf_generator import generate_pdf_reports

def main():
    while True:
        print("\n--- School Report Card System ---")
        print("1. Register Student")
        print("2. Enter Scores")
        print("3. Generate Report Cards (Console)")
        print("4. Generate PDF Report Cards")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            register_student()
        elif choice == "2":
            enter_scores()
        elif choice == "3":
            generate_report()
        elif choice == "4":
            generate_pdf_reports()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid option! Try again.")

if __name__ == "__main__":
    main()