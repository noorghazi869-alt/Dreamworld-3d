
class Staff:
    def __init__(self, staff_id, full_name, role, email, salary):
        self.__staff_id = staff_id
        self.__full_name = full_name
        self.__role = role
        self.__email = email
        self.__salary = salary

    # Getters
    def get_staff_id(self):
        return self.__staff_id

    def get_full_name(self):
        return self.__full_name

    def get_role(self):
        return self.__role

    def get_email(self):
        return self.__email

    def get_salary(self):
        return self.__salary

    # Setters
    def set_email(self, email):
        self.__email = email

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary

    # Display staff information
    def display_info(self):
        return {
            "Staff ID": self.__staff_id,
            "Full Name": self.__full_name,
            "Role": self.__role,
            "Email": self.__email,
            "Salary": self.__salary
        }
