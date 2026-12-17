class Service:
    shop_name = "PnC Computer Service Center"  

    def __init__(self, customer, labor_fee):
        self.customer = customer
        self.labor_fee = labor_fee

    def calculate_total(self, quantity=1):
        return self.labor_fee * quantity


class HardwareRepair(Service):
    def __init__(self, customer, labor_fee, parts_cost):
        super().__init__(customer, labor_fee)
        self.parts_cost = parts_cost

    def calculate_total(self, quantity=1):
        return super().calculate_total(quantity) + self.parts_cost


class SoftwareInstallation(Service):
    def __init__(self, customer, labor_fee, license_fee):
        super().__init__(customer, labor_fee)
        self.license_fee = license_fee

    def calculate_total(self, quantity=1):
        return super().calculate_total(quantity) + self.license_fee * quantity


def show_bill(service, service_type, quantity):
    print(f"Customer: {service.customer}")
    print(f"Service type: {service_type}")
    print(f"Quantity: {quantity}")
    print(f"Total bill: PHP {service.calculate_total(quantity):.2f}")
    print("-" * 35)


hardware = HardwareRepair("Ana", 500, 800)
software = SoftwareInstallation("Ben", 300, 200)

print(Service.shop_name)
print("-" * 35)

for quantity in (1, 2):
    show_bill(hardware, "Hardware Repair", quantity)

for quantity in (1, 3):
    show_bill(software, "Software Installation", quantity)