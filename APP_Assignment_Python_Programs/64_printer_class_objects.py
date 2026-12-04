# Create three printer objects and display their details and identities.
class Printer:
    def __init__(self, capacity, color_mode, printer_type):
        self.capacity = capacity
        self.color_mode = color_mode
        self.printer_type = printer_type

    def display(self):
        print("Capacity:", self.capacity, "pages per minute")
        print("Color mode:", self.color_mode)
        print("Printer type:", self.printer_type)

printer1 = Printer(20, "Color", "Inkjet")
printer2 = Printer(35, "Monochrome", "Laser")
printer3 = Printer(25, "Color", "Laser")

for printer in [printer1, printer2, printer3]:
    printer.display()
    print("Object identity:", id(printer))
    print()
