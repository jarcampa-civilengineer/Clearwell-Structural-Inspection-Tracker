# Clearwell Structural Inspection Tracker

A small Python command-line application for documenting visual structural inspections of clearwells and treated-water storage structures at drinking water treatment facilities.

## Requirements
- Python 3.9 or newer
- No third-party packages required

## Run
```bash
python main.py
```

## Workflow
1. Enter project, clearwell ID, facility location, inspector, inspection date, water-level condition, and access type.
2. Complete the structural checklist using PASS, DEFICIENCY, or N/A.
3. Add observations with severity, location, dimensions/extent, recommended action, and optional photo path.
4. Save the inspection and generate reports.

## Project files
- `main.py` — command-line interface
- `models.py` — inspection and observation data structures
- `checklist.py` — clearwell structural inspection prompts
- `validators.py` — validates required fields, dates, and severity
- `storage.py` — JSON record storage
- `inspection_manager.py` — inspection workflow and record management
- `report_generator.py` — HTML, JSON, and CSV report generation

## Generated output
- `data/clearwell_<ID>.json` — saved inspection record
- `reports/clearwell_inspection_<ID>.html` — printable inspection report
- `reports/clearwell_inspection_<ID>.json` — report data copy
- `reports/clearwell_observation_register.csv` — cumulative observation register

Open the HTML report in a browser and select **Print → Save as PDF** if a PDF copy is needed.

## Engineering and safety limitations
This tool is intended for inspection documentation and preliminary visual screening only. It does not determine structural adequacy, load capacity, watertightness, regulatory compliance, or acceptance. Hidden and submerged surfaces may not be inspected. Clearwell entry may require confined-space controls and facility-specific water-system hygiene procedures. Follow approved drawings, specifications, safety procedures, and qualified engineering review for all acceptance and repair decisions.
