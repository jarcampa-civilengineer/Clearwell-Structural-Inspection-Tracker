import csv
import html
import json
from pathlib import Path

class ReportGenerator:
    def generate(self, record):
        report_dir = Path("reports")
        report_dir.mkdir(parents=True, exist_ok=True)
        record_id = record["inspection_id"]

        json_path = report_dir / f"clearwell_inspection_{record_id}.json"
        json_path.write_text(json.dumps(record, indent=2), encoding="utf-8")

        checklist_rows = "".join(
            "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
                html.escape(row["item"]), html.escape(row["category"]),
                html.escape(row["status"]), html.escape(row["notes"])
            )
            for row in record["checklist"]
        )
        observation_rows = "".join(
            "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
                html.escape(row["observation_id"]), html.escape(row["severity"]),
                html.escape(row["category"]), html.escape(row["location"]),
                html.escape(row["dimensions_or_extent"]), html.escape(row["description"]),
                html.escape(row["recommended_action"])
            )
            for row in record["observations"]
        ) or '<tr><td colspan="7">No observations recorded.</td></tr>'

        deficiency_count = sum(row["status"] == "DEFICIENCY" for row in record["checklist"])
        high_count = sum(row["severity"] in {"HIGH", "CRITICAL"} for row in record["observations"])
        summary = "FOLLOW-UP REQUIRED" if deficiency_count or high_count else "DOCUMENTED - ENGINEERING REVIEW REQUIRED"

        page = f"""<!doctype html><html><head><meta charset="utf-8">
<title>Clearwell Structural Inspection {record_id}</title>
<style>
body {{ font: 14px Arial, sans-serif; margin: 32px; color: #222; }}
h1,h2 {{ color: #23445c; }}
table {{ border-collapse: collapse; width: 100%; margin: 12px 0 26px; }}
th,td {{ border: 1px solid #bbb; padding: 8px; text-align: left; vertical-align: top; }}
th {{ background: #eaf0f4; }}
.meta {{ line-height: 1.8; }}
@media print {{ body {{ margin: 15mm; }} }}
</style></head><body>
<h1>Clearwell Structural Inspection Report</h1>
<div class="meta">
<b>Project:</b> {html.escape(record['project'])}<br>
<b>Clearwell / Tank ID:</b> {html.escape(record['clearwell_id'])}<br>
<b>Facility location:</b> {html.escape(record['facility_location'])}<br>
<b>Inspector:</b> {html.escape(record['inspector'])}<br>
<b>Inspection date:</b> {html.escape(record['inspection_date'])}<br>
<b>Observed water level / condition:</b> {html.escape(record['observed_water_level'])}<br>
<b>Inspection access:</b> {html.escape(record['inspection_access'])}<br>
<b>Inspection ID:</b> {record_id}<br>
<b>Screening summary:</b> {summary}
</div>
<h2>Structural Inspection Checklist</h2>
<table><tr><th>Item</th><th>Category</th><th>Result</th><th>Notes</th></tr>
{checklist_rows}</table>
<h2>Structural Observations / Deficiencies</h2>
<table><tr><th>ID</th><th>Severity</th><th>Category</th><th>Location</th>
<th>Dimensions / extent</th><th>Description</th><th>Recommended action</th></tr>
{observation_rows}</table>
<h2>General Notes</h2>
<p>{html.escape(record.get('general_notes', '')) or 'None recorded.'}</p>
<h2>Limitations and Safety</h2>
<p>This record documents entered observations and is not a structural condition assessment,
load rating, watertightness certification, or determination of serviceability. Hidden or
submerged surfaces may not have been inspected. Clearwell entry may involve confined-space,
water-system, and hygiene controls; follow the facility's approved safety and entry procedures.
Acceptance criteria and repair decisions require approved project documents and qualified review.</p>
</body></html>"""

        html_path = report_dir / f"clearwell_inspection_{record_id}.html"
        html_path.write_text(page, encoding="utf-8")

        csv_path = report_dir / "clearwell_observation_register.csv"
        write_header = not csv_path.exists()
        with csv_path.open("a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if write_header:
                writer.writerow([
                    "Inspection ID", "Project", "Clearwell ID", "Date",
                    "Observation ID", "Severity", "Category", "Location",
                    "Dimensions / Extent", "Description", "Recommended Action", "Status"
                ])
            for row in record["observations"]:
                writer.writerow([
                    record_id, record["project"], record["clearwell_id"],
                    record["inspection_date"], row["observation_id"], row["severity"],
                    row["category"], row["location"], row["dimensions_or_extent"],
                    row["description"], row["recommended_action"], row["status"]
                ])

        return str(html_path)
