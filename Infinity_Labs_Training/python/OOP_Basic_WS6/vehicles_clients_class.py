class Engine:
    def __init__(self, volume, horse_power):
        self.volume = volume
        self.horse_power = horse_power


class Car(Engine):
    def __init__(self, car_id, volume, horse_power, color, to_100_time, door_num, air_bag_num):
        super().__init__(volume, horse_power)
        self.car_id = car_id
        self.color = color
        self.to_100_time = to_100_time
        self.door_num = door_num
        self.air_bag_num = air_bag_num


class Motorcycle(Engine):
    def __init__(self, motor_id, volume, horse_power, color, to_100_time, motor_type, drivetrain_type):
        super().__init__(volume, horse_power)
        self.motor_id = motor_id
        self.color = color
        self.to_100_time = to_100_time
        self.motor_type = motor_type
        self.drivetrain_type = drivetrain_type


class Client:
    def __init__(self, id, name, vehicle):
        self.id = id
        self.name = name
        self.vehicles = {vehicle.id: vehicle}

    def buy_vehicle(self, vehicle):
        self.vehicles[vehicle.id] = vehicle


class ClientBase:
    def __init__(self):
        self.clients = {}

    def get_client(self, id):
        client = self.clients.get(id, False)
        if client == False:
            print(f"Id {id} not found in system")
            return None
        return client

    def sell_new_vehicle(self, id, name, vehicle):
        if self.clients.get(id, None) is None:
            new_client = Client(id, name, vehicle)
            self.clients[id] = new_client
        else:
            self.clients[id].buy_vehicle(vehicle)
