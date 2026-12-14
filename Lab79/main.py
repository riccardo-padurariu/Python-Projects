from Lab79.repository import PersonRepository, EventRepository, FilePersonRepository, FileEventRepository
from Lab79.service import Service
from Lab79.tests import run_all
from Lab79.ui import UI



if __name__ == "__main__":
    run_all()


    person_repository = PersonRepository()
    event_repository = EventRepository()
    file_person_repository = FilePersonRepository("person_data.txt")
    file_event_repository = FileEventRepository("event_data.txt")


    person_service = Service(person_repository)
    event_service = Service(event_repository)
    file_person_service = Service(file_person_repository)
    file_event_service = Service(file_event_repository)

    ui = UI(person_service, event_service,file_person_service, file_event_service)

    ui.render_ui()