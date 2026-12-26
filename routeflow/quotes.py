class QuoteService:
    def __init__(self, tariffs):
        self.tariffs = tariffs
        self._recent = {}
        self._version = tariffs.version

    def quote(self, zone, weight, service):
        if self._version != self.tariffs.version:
            self.refresh()
        route = (zone, weight, service)
        if route not in self._recent:
            self._recent[route] = self.tariffs.calculate(zone, weight, service)
        return self._recent[route]

    def refresh(self):
        self._recent.clear()
        self._version = self.tariffs.version