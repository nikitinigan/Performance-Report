class BaseReport:
    reports = {}
    
    @classmethod
    def register(cls, report_class):
        name = report_class.name
        instance = report_class()
        cls.reports[name] = instance
        return report_class
    
    @classmethod
    def get(cls, report_name: str):
        report_instance = cls.reports.get(report_name)
        if report_instance:
            return report_instance.generate
        return None
    
    def generate(self, data):
        raise NotImplementedError("Дочерний класс должен реализовать этот метод")

def report(cls):
    return BaseReport.register(cls)


def get_report(name: str):
    return BaseReport.get(name)


