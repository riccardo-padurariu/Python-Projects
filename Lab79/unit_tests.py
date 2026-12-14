import unittest

from Lab79.Domain.person import Person
from Lab79.Domain.event import Event
from Lab79.repository import PersonRepository, EventRepository
from Lab79.service import Service


class TestCaseRepository(unittest.TestCase):
    def setUp(self):
        self.person_repository = PersonRepository()
        self.event_repository = EventRepository()

        self.person1 = Person("12353323", "name1 surname1", "address1")
        self.person2 = Person("98134698", "name2 surname2", "address2")
        self.person3 = Person("09432867", "name3 surname3", "address3")
        self.person4 = Person("65759912", "name4 surname4", "address4")

        self.initial_persons = [self.person1, self.person4, self.person2, self.person3].copy()
        self.person_repository.set_elements([self.person1, self.person4, self.person2, self.person3])

        self.event1 = Event("46134614","20/12/2026",180,"description1")
        self.event2 = Event("09134614", "25/12/2026", 150, "description2")
        self.event3 = Event("61093466", "14/11/2026", 100, "description3")
        self.event4 = Event("19043606", "14/01/2027", 240, "description4")

        self.initial_events = [self.event4, self.event1, self.event3, self.event2]
        self.event_repository.set_elements(self.initial_events)

    def tearDown(self):
        self.person_repository.set_elements(self.initial_persons)
        self.event_repository.set_elements(self.initial_events)


    def test_create(self):
        self.person_repository.add(Person("13461346", "name1 surname1", "address1"))
        self.assertTrue(self.person_repository.get_elements()[0].get_name() == "name1 surname1")
        self.assertTrue(len(self.person_repository.get_elements()) == 5)
        self.assertEqual(self.person_repository.get_elements()[1].get_id(), "65759912")

    def test_get_element(self):
        self.assertEqual(self.person_repository.get_element("12432555"), None)
        self.assertTrue(self.person_repository.get_element("98134698") == self.person2)
        self.assertEqual(self.person_repository.get_element("09432867"), self.person3)
