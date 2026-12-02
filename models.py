from datetime import datetime
from uuid import uuid4

def create_inspection(project, clearwell_id, location, inspector, date,
                      water_level, access, checklist):
    return {
        "inspection_id": str(uuid4())[:8].upper(),
        "project": project,
        "clearwell_id": clearwell_id,
        "facility_location": location,
        "inspector": inspector,
        "inspection_date": date,
        "observed_water_level": water_level,
        "inspection_access": access,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "checklist": checklist,
        "observations": [],
        "general_notes": ""
    }

def create_observation(description, category, severity, location,
                       dimensions, action, photo=""):
    return {
        "observation_id": str(uuid4())[:8].upper(),
        "description": description,
        "category": category,
        "severity": severity,
        "location": location,
        "dimensions_or_extent": dimensions,
        "recommended_action": action,
        "photo_path": photo,
        "status": "OPEN"
    }
