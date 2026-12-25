
class Booking:
    def __init__(self, booking_id, visitor_id, ticket_id, visit_date, number_of_tickets):
        self.__booking_id = booking_id
        self.__visitor_id = visitor_id
        self.__ticket_id = ticket_id
        self.__visit_date = visit_date
        self.__number_of_tickets = number_of_tickets
        self.__status = "Confirmed"

    # Getters
    def get_booking_id(self):
        return self.__booking_id

    def get_visitor_id(self):
        return self.__visitor_id

    def get_ticket_id(self):
        return self.__ticket_id

    def get_visit_date(self):
        return self.__visit_date

    def get_number_of_tickets(self):
        return self.__number_of_tickets

    def get_status(self):
        return self.__status

    # Setters
    def set_visit_date(self, visit_date):
        self.__visit_date = visit_date

    def set_number_of_tickets(self, number):
        if number > 0:
            self.__number_of_tickets = number

    def cancel_booking(self):
        self.__status = "Cancelled"

    # Display booking information
    def display_info(self):
        return {
            "Booking ID": self.__booking_id,
            "Visitor ID": self.__visitor_id,
            "Ticket ID": self.__ticket_id,
            "Visit Date": self.__visit_date,
            "Number of Tickets": self.__number_of_tickets,
            "Status": self.__status
        }
