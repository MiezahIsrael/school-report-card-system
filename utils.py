def grading(score):
    if score >= 80:
        return "A", "Excellent"
    elif score >= 70:
        return "B", "Very Good"
    elif score >= 60:
        return "C", "Good"
    elif score >= 50:
        return "D", "Credit"
    elif score >= 40:
        return "E", "Pass"
    else:
        return "F", "Fail"

def average(scores):
    return sum(scores) / len(scores)