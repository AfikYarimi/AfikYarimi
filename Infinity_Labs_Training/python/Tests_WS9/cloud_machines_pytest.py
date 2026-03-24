import time

import pytest

from cloud_services import Machine, MachineBase

@pytest.fixture
def m_base():
    new_base = MachineBase()
    return new_base

def test_add_machine(m_base):
    assert m_base.add_machine("a", 1) == True
    assert m_base.machine_dict.get("a", None) != None
    assert m_base.machine_dict.get("b", None) == None

def test_no_duplicated_machines(m_base):
    assert m_base.add_machine("a", 1) == True
    assert m_base.add_machine("a", 1) == False
    assert m_base.add_machine("a", 2) == False
    assert m_base.machine_dict.get("a", None) != None

def test_no_override_machines(m_base):
    assert m_base.add_machine("a", 1) == True
    m_id = id(m_base.machine_dict["a"])
    assert m_base.add_machine("a", 1) == False
    new_m_id = id(m_base.machine_dict["a"])
    assert m_id == new_m_id

def test_start_machine(m_base):
    assert m_base.add_machine("a", 1) == True
    assert m_base.start_machine("a") == True

def test_start_machine_invalid_input(m_base):
    assert m_base.add_machine("a", 1) == True
    assert m_base.start_machine("b") == False

def test_stop_machine(m_base):
    assert m_base.add_machine("a", 1) == True
    assert m_base.stop_machine("a") == True

def test_stop_machine_invalid_input(m_base):
    assert m_base.add_machine("a", 1) == True
    assert m_base.stop_machine("b") == False

def test_get_machine_cost(m_base):
    assert m_base.add_machine("a", 1) == True
    assert m_base.start_machine("a") == True
    assert m_base.add_machine("b", 2) == True
    assert m_base.start_machine("b") == True
    time.sleep(61)
    assert m_base.get_machine_cost("a") == 2
    assert m_base.get_machine_cost("b") == 5

def test_delete_machine(m_base):
    assert m_base.add_machine("a", 1) == True
    assert m_base.machine_dict.get("a", None) != None
    assert m_base.delete_machine("a") == True
    assert m_base.deleted_machine.get("a", None) != None
    assert m_base.deleted_machine.get("b", None) == None

def test_add_deleted_machine(m_base):
    assert m_base.add_machine("a", 1) == True
    assert m_base.start_machine("a") == True
    time.sleep(61)
    machine_cost = m_base.get_machine_cost("a")
    assert m_base.delete_machine("a") == True
    assert m_base.add_machine("a") == True
    new_machine_cost = m_base.get_machine_cost("a")
    assert m_base.machine_dict["a"].get_status() == False
    assert machine_cost == new_machine_cost

def test_get_all_machine_cost(m_base):
    m_base = MachineBase()
    m_base.add_machine("a", 1)
    m_base.add_machine("b", 1)
    m_base.add_machine("c", 1)
    m_base.add_machine("d", 2)
    m_base.start_machine("a")
    m_base.start_machine("b")
    m_base.start_machine("c")
    m_base.start_machine("d")
    time.sleep(61)
    assert m_base.get_all_machine_cost() == 11
    m_base.add_machine("e", 2)
    m_base.start_machine("e")
    time.sleep(61)
    assert m_base.get_all_machine_cost() == 27
    m_base.stop_machine("b")
    time.sleep(61)
    assert m_base.get_all_machine_cost() == 41
    m_base.delete_machine("a")
    time.sleep(61)
    assert m_base.get_all_machine_cost() == 53