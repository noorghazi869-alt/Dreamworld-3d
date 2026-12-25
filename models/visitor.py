
class Visitor:
    def __init__(self, visitor_id, full_name, age, email, phone):
        self.__visitor_id = visitor_id
        self.__full_name = full_name
        self.__age = age
        self.__email = email
        self.__phone = phone

    # Getters
    def get_visitor_id(self):
        return self.__visitor_id

    def get_full_name(self):
        return self.__full_name

    def get_age(self):
        return self.__age

    def get_email(self):
        return self.__email

    def get_phone(self):
        return self.__phone

    # Setters
    def set_full_name(self, name):
        self.__full_name = name

    def set_age(self, age):
        if age > 0:
            self.__age = age

    def set_email(self, email):
        self.__email = email

    def set_phone(self, phone):
        self.__phone = phone

    # Display visitor information
    def display_info(self):
        return {
            "Visitor ID": self.__visitor_id,
            "Full Name": self.__full_name,
            "Age": self.__age,
            "Email": self.__email,
            "Phone": self.__phone
        }
