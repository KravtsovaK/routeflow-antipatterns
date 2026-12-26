class ReceiptService:
    def __init__(self, store, quotes):
        self.store = store
        self.quotes = quotes

    def receipt(self, number):
        item = self.store.get(number)
        return {"number": number, "service": item.service,
                "amount": item.amount}

class DispatchService:
    PRIORITY = frozenset({"express", "overnight"})
    def lane(self, booking):
        return "priority" if booking.service in self.PRIORITY else "regular"
    
