import tempfile
import csv
import os
from app.main import load_data


def test_load_data():
    data1 = [
        {
            "name": "Alex",
            "position": "Backend",
            "completed_tasks": "10",
            "performance": "4.5",
            "skills": "Python",
            "team": "API",
            "experience_years": "2",
        },
    ]

    data2 = [
        {
            "name": "Marina",
            "position": "QA",
            "completed_tasks": "8",
            "performance": "4.2",
            "skills": "Postman",
            "team": "Test",
            "experience_years": "1",
        },
    ]
    tempfiles = []

    for i, d in enumerate([data1, data2]):
        fd, path = tempfile.mkstemp(suffix='.csv')
        with os.fdopen(fd, 'w', encoding='utf-8', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=d[0].keys())
            writer.writeheader()
            for row in d:
                writer.writerow(row)
        tempfiles.append(path)
    try:
        records = load_data(tempfiles)
        assert len(records) == 2
        assert any(x["name"] == "Alex" for x in records)
        assert any(x["name"] == "Marina" for x in records)
    finally:
        for path in tempfiles:
            os.unlink(path)
