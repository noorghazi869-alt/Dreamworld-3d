# ==========================================
# DREAMWORLD - REPORTS SYSTEM
# ==========================================

from datetime import datetime


class ParkReports:

    def __init__(self, park_manager):
        self.__park_manager = park_manager

    # Generate park statistics
    def generate_report(self):

        stats = self.__park_manager.get_statistics()

        report = {
            "Park Name": stats["Park Name"],
            "Total Visitors": stats["Total Visitors"],
            "Total Tickets": stats["Total Tickets"],
            "Total Attractions": stats["Total Attractions"],
            "Total Bookings": stats["Total Bookings"],
            "Total Staff": stats["Total Staff"],
            "Report Date": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        return report

    # Display report
    def display_report(self):

        report = self.generate_report()

        print("\n" + "=" * 45)
        print("       DREAMWORLD PARK REPORT")
        print("=" * 45)

        for key, value in report.items():
            print(f"{key}: {value}")

        print("=" * 45)

        return report