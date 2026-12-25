
class Attraction:
    def __init__(self, attraction_id, name, category, min_age, price):
        self.__attraction_id = attraction_id
        self.__name = name
        self.__category = category
        self.__min_age = min_age
        self.__price = price
        self.__status = "Available"

    # Getters
    def get_attraction_id(self):
        return self.__attraction_id

    def get_name(self):
        return self.__name

    def get_category(self):
        return self.__category

    def get_min_age(self):
        return self.__min_age

    def get_price(self):
        return self.__price

    def get_status(self):
        return self.__status

    # Setters
    def set_name(self, name):
        self.__name = name

    def set_price(self, price):
        if price >= 0:
            self.__price = price

    def set_status(self, status):
        if status in ["Available", "Maintenance", "Closed"]:
            self.__status = status

    # Check visitor eligibility
    def check_eligibility(self, visitor_age):
        return visitor_age >= self.__min_age

    # Display attraction information
    def display_info(self):
        return {
            "Attraction ID": self.__attraction_id,
            "Name": self.__name,
            "Category": self.__category,
            "Minimum Age": self.__min_age,
            "Price": self.__price,
            "Status": self.__status
        }
