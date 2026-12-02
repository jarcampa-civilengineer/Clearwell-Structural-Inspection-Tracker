from inspection_manager import InspectionManager
from report_generator import ReportGenerator

def ask(prompt, default=""):
    suffix = f" [{default}]" if default else ""
    value = input(f"{prompt}{suffix}: ").strip()
    return value or default

def main():
    manager = InspectionManager()
    print("\n=== CLEARWELL STRUCTURAL INSPECTION TRACKER ===")
    project = ask("Project name")
    clearwell_id = ask("Clearwell / tank ID")
    location = ask("Facility location / area")
    inspector = ask("Inspector")
    date = ask("Inspection date (YYYY-MM-DD)")
    water_level = ask("Observed water level / operating condition")
    access = ask("Inspection access (interior / exterior / partial)", "partial")

    record = manager.create_inspection(
        project, clearwell_id, location, inspector, date, water_level, access
    )

    print("\n--- Structural inspection checklist ---")
    for index, item in enumerate(record["checklist"]):
        print(f"\n{index + 1}. {item['item']} [{item['category']}]")
        print(f"   Inspection guidance: {item['guidance']}")
        status = ask("   Result: PASS / DEFICIENCY / N/A", "N/A").upper()
        while status not in {"PASS", "DEFICIENCY", "N/A"}:
            status = ask("   Enter PASS, DEFICIENCY, or N/A").upper()
        record["checklist"][index]["status"] = status
        record["checklist"][index]["notes"] = ask("   Field notes / measurements")

    print("\n--- Add structural observations (blank description to finish) ---")
    while True:
        description = ask("Observation description")
        if not description:
            break
        category = ask("Category", "Concrete")
        severity = ask("Severity: LOW / MEDIUM / HIGH / CRITICAL", "MEDIUM").upper()
        while severity not in {"LOW", "MEDIUM", "HIGH", "CRITICAL"}:
            severity = ask("Enter LOW, MEDIUM, HIGH, or CRITICAL").upper()
        location_detail = ask("Specific location (wall, slab, grid, elevation)")
        dimensions = ask("Approximate dimensions / extent (if measured)")
        action = ask("Recommended follow-up / action")
        photo = ask("Photo file path (optional)")
        manager.add_observation(
            record, description, category, severity,
            location_detail, dimensions, action, photo
        )

    record["general_notes"] = ask("General inspection notes")
    json_path = manager.save(record)
    html_path = ReportGenerator().generate(record)

    print("\nInspection record saved.")
    print(f"JSON: {json_path}")
    print(f"HTML report: {html_path}")
    print("Open the HTML report in a browser and select Print > Save as PDF if needed.")

if __name__ == "__main__":
    main()
