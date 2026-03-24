from datetime import datetime


class Machine:
    def __init__(self, m_id, m_type):
        self.m_type = m_type
        self.m_id = m_id
        self._rate_cost(m_type)
        self.__total_cost = 0
        self.__is_on = False
        self.start_time = None

    def _rate_cost(self, m_type):
        if m_type == 1:
            self._price_per_min = 2
        elif m_type == 2:
            self._price_per_min = 5
        else:
            pass

    def get_total_price(self):
        pass

    def turn_on(self):
        pass

    def turn_off(self):
        pass

    def get_status(self):
        pass


class MachineBase:
    def __init__(self):
        self.machine_dict = {}
        self.__total_cost = 0
        self.deleted_machine = {}

    def _update_total_cost(self):
        pass

    def add_machine(self, m_id, m_type):
        pass

    def get_machine_cost(self, m_id):
        pass

    def start_machine(self, m_id):
        pass

    def stop_machine(self, m_id):
        pass

    def get_all_machine_cost(self):
        pass

    def delete_machine(self, m_id):
        pass



