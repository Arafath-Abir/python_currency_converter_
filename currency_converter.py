
      
class CurrencyConverter:
    exchange_rates = {
        "USD": 1.0,
        "BDT": 121.75,
        "EUR": 0.88,
        "GBP": 0.75
    }

    def __init__(self, amount, from_currency, to_currency):
        self.amount = amount
        self.from_currency = from_currency.upper()
        self.to_currency = to_currency.upper()

    def convert(self):
        if self.from_currency not in CurrencyConverter.exchange_rates or \
           self.to_currency not in CurrencyConverter.exchange_rates:
            return "Invalid currency - not in our system"

        base_amount = self.amount / \
            CurrencyConverter.exchange_rates[self.from_currency]
        converted_amount = base_amount * \
            CurrencyConverter.exchange_rates[self.to_currency]
        return round(converted_amount, 2)

    @classmethod
    def update_rate(cls, currency, new_rate):
        cls.exchange_rates[currency.upper()] = new_rate

    @staticmethod
    def is_valid_currency(code):
        return code.upper() in CurrencyConverter.exchange_rates


class Logger:
    def log(self, user, converter):
        result = converter.convert()
        print(
            f"Record: {user} converted {converter.amount} {converter.from_currency} to {result} {converter.to_currency}")


if __name__ == "__main__":
    
        amount = float(input("Enter amount: "))
        from_curr = input("Enter Your Currency: ").upper()
        to_curr = input("Enter Your Desired Currency: ").upper()
        user = input("Enter Your Name: ")

        conveter = CurrencyConverter(amount,from_curr, to_curr)
        if not CurrencyConverter.is_valid_currency(from_curr)or not CurrencyConverter.is_valid_currency(to_curr):
            print("Invalid Currency - we don't have that currency")
        else:
            Logger_object = Logger()
            Logger_object .log(user,conveter)
            



