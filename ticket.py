
class Ticket:
    def __init__(self, ticket_id, visitor_id, ticket_type, price, purchase_date):
        self.__ticket_id = ticket_id
        self.__visitor_id = visitor_id
        self.__ticket_type = ticket_type
        self.__price = price
        self.__purchase_date = purchase_date

    # Getters
    def get_ticket_id(self):
        return self.__ticket_id

    def get_visitor_id(self):
        return self.__visitor_id

    def get_ticket_type(self):
        return self.__ticket_type

    def get_price(self):
        return self.__price

    def get_purchase_date(self):
        return self.__purchase_date

    # Setters
    def set_ticket_type(self, ticket_type):
        self.__ticket_type = ticket_type

    def set_price(self, price):
        if price >= 0:
            self.__price = price

    # Display ticket information
    def display_info(self):
        return {
            "Ticket ID": self.__ticket_id,
            "Visitor ID": self.__visitor_id,
            "Ticket Type": self.__ticket_type,
            "Price": self.__price,
            "Purchase Date": self.__purchase_date
        }
