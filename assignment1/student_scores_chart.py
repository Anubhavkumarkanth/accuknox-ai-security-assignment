import sys
from pathlib import Path

import matplotlib.pyplot as plt
import requests

SCORE_LINK = "http://127.0.0.1:8000/students"
SCORE_CHART = Path(__file__).with_name("scores.png")


def get_students(chosen_link):
    score_reply = requests.get(chosen_link, timeout=10)
    score_reply.raise_for_status()
    return score_reply.json()


def get_marks(one_student):
    return one_student["score"]


def find_average(student_list):
    all_marks = []
    for one_student in student_list:
        all_marks.append(get_marks(one_student))
    return sum(all_marks) / len(all_marks)


def make_chart(student_list, avg_marks):
    sorted_students = sorted(student_list, key=get_marks, reverse=True)
    student_names = []
    student_marks = []
    for one_student in sorted_students:
        student_names.append(one_student["name"])
        student_marks.append(one_student["score"])

    chart_fig, chart_ax = plt.subplots(figsize=(9, 4.5))
    bar_places = range(len(student_names))
    chart_ax.bar(
        bar_places,
        student_marks,
        width=0.35,
        color="#257de0",
        tick_label=student_names,
    )

    chart_ax.axhline(avg_marks, color="#666666", linewidth=1.5, linestyle="--")
    chart_ax.text(
        1.01,
        avg_marks,
        f"Average {avg_marks:.1f}",
        transform=chart_ax.get_yaxis_transform(),
        va="center",
        color="#666666",
    )

    chart_ax.set_title("Test scores by student", loc="left")
    chart_ax.set_ylabel("Score out of 100")
    chart_ax.set_ylim(0, 100)
    chart_ax.set_axisbelow(True)
    chart_ax.yaxis.grid(color="#e5e5e5")
    chart_ax.tick_params(length=0)
    chart_ax.spines[["top", "right", "left"]].set_visible(False)

    chart_fig.savefig(SCORE_CHART, dpi=150, bbox_inches="tight")


def main():
    if len(sys.argv) > 1:
        chosen_link = sys.argv[1]
    else:
        chosen_link = SCORE_LINK

    try:
        student_list = get_students(chosen_link)
    except requests.RequestException as score_error:
        sys.exit(f"Could not fetch scores: {score_error}\nIs student_api.py running?")

    if not student_list:
        sys.exit("The API returned no students.")

    avg_marks = find_average(student_list)
    make_chart(student_list, avg_marks)
    print(f"{len(student_list)} students, average score {avg_marks:.1f}")
    print(f"Chart saved to {SCORE_CHART.name}")


if __name__ == "__main__":
    main()
