import time
from datetime import datetime


class Machine:
    def __init__(self, m_id, m_type=1):
        self.m_type = m_type
        self.m_id = m_id
        self._rate_cost(m_type)
        self._total_cost = 0
        self.__is_on = False
        self.start_time = None

    def _rate_cost(self, m_type):
        if m_type == 1:
            self._price_per_min = 2
        elif m_type == 2:
            self._price_per_min = 5
        else:
            print(f"m_type: Expected values - 1, 2 got {m_type}")

    def get_total_price(self):
        if not self.__is_on:
            return self._total_cost
        return self._total_cost + self.__calculate_diff_time()

    def turn_on(self):
        if self.__is_on:
            print(f"Machine {self.m_id} is already ON")
        else:
            self.start_time = datetime.now()
            self.__is_on = True

    def turn_off(self):
        if self.__is_on:
            self._total_cost += self.__calculate_diff_time()
            self.start_time = None
            self.__is_on = False
        else:
            print(f"Machine {self.m_id} is already OFF")

    def get_status(self):
        return self.__is_on

    def __calculate_diff_time(self):
        total_seconds = (datetime.now() - self.start_time).total_seconds()
        return int(total_seconds / 60) * self._price_per_min


class MachineBase:
    def __init__(self):
        self.machine_dict = {}
        self.deleted_machine = {}

    def add_machine(self, m_id, m_type=1):
        if self.machine_dict.get(m_id, False):
            print(f"This machine ID already exists: {m_id}")
            return False
        else:
            machine = Machine(m_id, m_type)
            self.machine_dict.update({m_id: machine})
            if self.deleted_machine.get(m_id) is not None:
                self.machine_dict[m_id]._total_cost += self.deleted_machine[m_id]
                del self.deleted_machine[m_id]
            return True

    def get_machine_cost(self, m_id):
        if not self.machine_dict.get(m_id, False):
            print(f"No machine with this ID exist: {m_id}")
            return None
        else:
            return self.machine_dict[m_id].get_total_price()

    def start_machine(self, m_id):
        if not self.machine_dict.get(m_id, False):
            print(f"No machine with this ID exist: {m_id}")
            return False
        else:
            self.machine_dict[m_id].turn_on()
            return True

    def stop_machine(self, m_id):
        if not self.machine_dict.get(m_id, False):
            print(f"No machine with this ID exist: {m_id}")
            return False
        else:
            self.machine_dict[m_id].turn_off()
            return True

    def get_all_machine_cost(self):
        machines_sum = 0
        for key in self.machine_dict.keys():
            machines_sum += self.machine_dict[key].get_total_price()
        return sum(self.deleted_machine.values()) + machines_sum

    def delete_machine(self, m_id):
        self.machine_dict[m_id].turn_off()
        self.deleted_machine[m_id] = self.machine_dict[m_id].get_total_price()
        del self.machine_dict[m_id]
        return True

