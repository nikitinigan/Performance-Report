import csv
import pytest
from app.performance_report import PerformanceReport


def test_performance_report():
    with open("data/employees2.csv", encoding="utf-8", newline="") as file:
        data = list(csv.DictReader(file))

    report_data = PerformanceReport().generate(data)
    rows = report_data["table"]

    assert rows[0][1] == "DevOps Engineer"
    assert rows[0][2] == "4.90"
    assert rows[1][1] == "Backend Developer"
    assert float(rows[1][2]) == pytest.approx(4.8, 0.01)
    assert rows[-1][1] == "QA Engineer"
