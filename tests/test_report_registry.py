from app.base import BaseReport, report
from app.performance_report import PerformanceReport


def test_register_decorator(monkeypatch):
    monkeypatch.setattr(BaseReport, "reports", {})

    @report
    class TestReport(BaseReport):
        name = "test"

        def generate(self, data):
            return {"headers": ["h"], "table": [["ok"]]}

    fn = BaseReport.get("test")
    assert callable(fn)
    result = fn([])
    assert result["table"] == [["ok"]]


def test_get_return_none_for_unknown_report(monkeypatch):
    monkeypatch.setattr(BaseReport, "reports", {})
    assert BaseReport.get("missing") is None

