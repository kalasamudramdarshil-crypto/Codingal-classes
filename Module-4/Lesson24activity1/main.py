class IOString:
    def __init__(self):
        self.str1 = ""
    def get_string(self):
        self.str1 = input("Enter string")
    def print_string(self):
        print("result string is:", self.str1.upper())

obj1 = IOString()
obj1.get_string()
obj1.print_string()       