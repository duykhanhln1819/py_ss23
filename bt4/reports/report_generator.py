from utils.score_utils import (
    calculate_average,
    classify_student
)

from datetime import datetime
from colorama import Fore


def display_student_scores(records):

    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- DANH SÁCH ĐIỂM SINH VIÊN ---")

    for index, student in enumerate(records, start=1):

        average = calculate_average(
            student["scores"]
        )

        rank = classify_student(average)

        print(
            f"{index}. [{student['student_id']}] "
            f"{student['name']} | "
            f"Điểm: {student['scores']} | "
            f"ĐTB: {average:.2f} - {rank}"
        )

    print("-" * 40)


def export_learning_report(records):

    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed_students = 0

    for student in records:

        avg = calculate_average(
            student["scores"]
        )

        if avg >= 5:
            passed_students += 1

    failed_students = (
        total_students - passed_students
    )

    with open(
            "learning_report.txt",
            "w",
            encoding="utf8") as file:

        file.write(
            f"Thời gian tạo: "
            f"{datetime.now()}\n"
        )

        file.write(
            f"Tổng số sinh viên: "
            f"{total_students}\n"
        )

        file.write(
            f"Đạt yêu cầu: "
            f"{passed_students}\n"
        )

        file.write(
            f"Cần cải thiện: "
            f"{failed_students}\n"
        )

    print(
        Fore.GREEN +
        ">> Đã xuất báo cáo ra file learning_report.txt"
    )