from collections import defaultdict
from app.base import BaseReport, report


@report
class PerformanceReport(BaseReport):
    name = "performance"
    
    def generate(self, data):
        perf_by_position = defaultdict(list)
        for row in data:
            try:
                pos = row['position']
                perf = float(row['performance'])
                perf_by_position[pos].append(perf)
            except (KeyError, ValueError):
                continue
        results = []
        for pos, vals in perf_by_position.items():
            avg = sum(vals)/len(vals) if vals else 0.0
            results.append({"position": pos, "performance": avg})
        results.sort(key=lambda x: x["performance"], reverse=True)
        table = [
            [idx + 1, r["position"], f"{r['performance']:.2f}"]
            for idx, r in enumerate(results)
        ]
        return {"headers": ["id", "position", "performance"], "table": table}
