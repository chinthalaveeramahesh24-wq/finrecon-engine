paid_amounts = [1000, 450, 1000, 900]
expected = 500


class PaidAmount:
    """Represent and report a payment amount against its expected value."""

    def __init__(self, amount, expected):
        self.amount = amount
        self.expected = expected

    def compare(self):
        if self.amount == self.expected:
            return f"MATCH ({self.expected})"
        return f"SHORT/MISMATCH (expected {self.expected}, got {self.amount})"


for amount in paid_amounts:
    print(PaidAmount(amount, expected).compare())