# Developer Performance Report

Агрегирует performance по позициям из CSV

## Быстрый старт
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.main --files data/employees1.csv data/employees2.csv --report performance
```

## Тесты
```bash
pytest
```


## Добавление нового отчета
```python
from app.base import BaseReport, report

@report
class NameOfNewReport(BaseReport):
    name = "NameOfNewReport"

    def generate(self, data):
        # логика
```

