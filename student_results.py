"""Student Result System using pandas, DataFrames and if-else.
Install: pip install pandas
Run:     python student_results.py
"""
import pandas as pd

SUBJECTS = ["Math", "English", "Physics", "Computer"]
PASS_MARKS = 40


# ---------- 1. Create the data ----------
def create_data():
    """Return a DataFrame with sample student records."""
    data = {
        "Roll_No": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
        "Name": ["Ali", "Sara", "Ahmed", "Ayesha", "Bilal",
                 "Hina", "Usman", "Fatima", "Hamza", "Zainab"],
        "Class": ["A", "B", "A", "B", "A", "B", "A", "B", "A", "B"],
        "Math": [85, 92, 45, 78, 33, 66, 55, 95, 28, 74],
        "English": [78, 88, 52, 81, 47, 59, 61, 90, 35, 68],
        "Physics": [90, 85, 38, 75, 41, 70, 49, 93, 30, 80],
        "Computer": [88, 95, 60, 84, 55, 72, 58, 98, 44, 77],
        "Attendance": [92, 96, 70, 88, 65, 81, 76, 99, 55, 85],
    }
    return pd.DataFrame(data)


# ---------- 2. If-else rules ----------
def get_grade(percentage):
    """Return a grade based on the percentage."""
    if percentage >= 80:
        return "A+"
    elif percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= PASS_MARKS:
        return "D"
    else:
        return "F"


def get_status(row):
    """A student must pass every subject to pass."""
    for subject in SUBJECTS:
        if row[subject] < PASS_MARKS:
            return "Fail"
    return "Pass"


def get_remarks(row):
    """Give a remark using marks and attendance."""
    if row["Status"] == "Fail":
        return "Needs extra classes"
    elif row["Attendance"] < 75:
        return "Improve attendance"
    elif row["Percentage"] >= 80:
        return "Excellent"
    elif row["Percentage"] >= 60:
        return "Good"
    else:
        return "Work harder"


def get_scholarship(row):
    """Scholarship needs high marks and high attendance."""
    if row["Status"] == "Pass" and row["Percentage"] >= 85:
        if row["Attendance"] >= 90:
            return "Full"
        else:
            return "Half"
    else:
        return "No"


# ---------- 3. Calculations ----------
def calculate_results(df):
    """Add new columns to the DataFrame."""
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = (df["Total"] / (len(SUBJECTS) * 100) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(get_grade)
    df["Status"] = df.apply(get_status, axis=1)
    df["Remarks"] = df.apply(get_remarks, axis=1)
    df["Scholarship"] = df.apply(get_scholarship, axis=1)
    df["Position"] = df["Total"].rank(ascending=False, method="min").astype(int)
    return df


# ---------- 4. Reports ----------
def print_heading(title):
    print("\n" + "=" * 70)
    print(title.center(70))
    print("=" * 70)


def show_all_results(df):
    print_heading("ALL STUDENT RESULTS")
    columns = ["Roll_No", "Name", "Class", "Total", "Percentage",
               "Grade", "Status", "Position"]
    print(df[columns].to_string(index=False))


def show_top_students(df):
    print_heading("TOP 3 STUDENTS")
    top = df.sort_values("Total", ascending=False).head(3)
    print(top[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))


def show_failed_students(df):
    print_heading("FAILED STUDENTS")
    failed = df[df["Status"] == "Fail"]
    if failed.empty:
        print("Great! No student failed.")
    else:
        print(failed[["Name"] + SUBJECTS].to_string(index=False))


def show_subject_report(df):
    print_heading("SUBJECT REPORT")
    for subject in SUBJECTS:
        average = df[subject].mean()
        if average >= 70:
            level = "Strong"
        elif average >= 55:
            level = "Average"
        else:
            level = "Weak"
        print(f"{subject:<10} Average: {average:5.1f}  "
              f"Highest: {df[subject].max():3}  "
              f"Lowest: {df[subject].min():3}  ({level})")


def show_class_report(df):
    print_heading("CLASS COMPARISON")
    averages = df.groupby("Class")["Percentage"].mean().round(2)
    print(averages.to_string())
    if averages["A"] > averages["B"]:
        print("\nClass A performed better.")
    elif averages["B"] > averages["A"]:
        print("\nClass B performed better.")
    else:
        print("\nBoth classes performed equally.")


def show_remarks(df):
    print_heading("REMARKS AND SCHOLARSHIPS")
    columns = ["Name", "Attendance", "Remarks", "Scholarship"]
    print(df[columns].to_string(index=False))


def show_summary(df):
    print_heading("SUMMARY")
    passed = len(df[df["Status"] == "Pass"])
    failed = len(df) - passed
    print(f"Total students : {len(df)}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    print(f"Pass rate      : {passed / len(df) * 100:.1f}%")


# ---------- 5. Main program ----------
def main():
    df = calculate_results(create_data())
    show_all_results(df)
    show_top_students(df)
    show_failed_students(df)
    show_subject_report(df)
    show_class_report(df)
    show_remarks(df)
    show_summary(df)
    df.to_csv("student_results.csv", index=False)
    print("\nResults saved to student_results.csv")


if __name__ == "__main__":
    main()
