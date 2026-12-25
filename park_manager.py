# ==========================================
# DREAMWORLD - PARK MANAGER
# ==========================================

from models.visitor import Visitor
from models.ticket import Ticket
from models.attraction import Attraction
from models.booking import Booking
from models.sttaf import Staff


class ParkManager:

    def __init__(self, park_name="DREAMWORLD"):
        self.__park_name = park_name
        self.__visitors = []
        self.__tickets = []
        self.__attractions = []
        self.__bookings = []
        self.__staff = []

    # Add Visitor
    def add_visitor(self, visitor):
        self.__visitors.append(visitor)
        return True

    # Add Ticket
    def add_ticket(self, ticket):
        self.__tickets.append(ticket)
        return True

    # Add Attraction
    def add_attraction(self, attraction):
        self.__attractions.append(attraction)
        return True

    # Add Booking
    def add_booking(self, booking):
        self.__bookings.append(booking)
        return True

    # Add Staff
    def add_staff(self, staff):
        self.__staff.append(staff)
        return True

    # Display Park Statistics
    def get_statistics(self):
        return {
            "Park Name": self.__park_name,
            "Total Visitors": len(self.__visitors),
            "Total Tickets": len(self.__tickets),
            "Total Attractions": len(self.__attractions),
            "Total Bookings": len(self.__bookings),
            "Total Staff": len(self.__staff)
        }

    # Display Park Information
    def display_park_info(self):
        return self.get_statistics()