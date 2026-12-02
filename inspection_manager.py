from checklist import build_checklist
from models import create_inspection, create_observation
from validators import required, validate_date, validate_severity
from storage import save_record, load_records

class InspectionManager:
    def create_inspection(self, project, clearwell_id, location, inspector,
                          date, water_level, access):
        project = required(project, "Project")
        clearwell_id = required(clearwell_id, "Clearwell ID")
        inspector = required(inspector, "Inspector")
        date = validate_date(date)
        return create_inspection(
            project, clearwell_id, location.strip(), inspector,
            date, water_level.strip(), access.strip(), build_checklist()
        )

    def add_observation(self, record, description, category, severity,
                        location, dimensions, action, photo=""):
        description = required(description, "Observation description")
        severity = validate_severity(severity)
        record["observations"].append(
            create_observation(
                description, category, severity, location,
                dimensions, action, photo
            )
        )

    def save(self, record):
        return save_record(record)

    def history(self):
        return load_records()
