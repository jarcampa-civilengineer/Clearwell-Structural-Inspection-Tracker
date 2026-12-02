CHECKLIST_ITEMS = [
    ("Roof / top slab", "Record visible cracking, deflection indicators, spalling, exposed reinforcement, and condition around openings.", "Concrete"),
    ("Interior walls", "Review accessible wall faces for cracking, leakage staining, scaling, honeycombing, or exposed reinforcement.", "Concrete"),
    ("Floor slab", "Record visible cracking, deterioration, deposits, joint condition, and localized settlement indicators.", "Concrete"),
    ("Wall-to-slab joints", "Inspect visible construction joints, waterstop-related distress, sealant condition, and seepage evidence.", "Joints"),
    ("Expansion / movement joints", "Record separation, damaged sealant, offsets, and other visible signs of movement.", "Joints"),
    ("Pipe penetrations and embeds", "Check accessible penetrations, sleeves, embedded items, and surrounding concrete for gaps or distress.", "Penetrations"),
    ("Waterproofing / protective lining", "Look for peeling, blistering, abrasion, discontinuities, or other visible lining defects.", "Waterproofing"),
    ("Columns, beams, and supports", "Inspect accessible structural members for cracking, spalling, corrosion staining, or deformation indicators.", "Structural members"),
    ("Access hatches, ladders, and platforms", "Record visible deterioration, loose connections, corrosion, and access limitations.", "Access"),
    ("Exterior walls and surrounding grade", "Note visible exterior distress, seepage, erosion, settlement, or drainage concerns.", "Site"),
    ("Water level and leakage evidence", "Document operating water level and visible leakage, dampness, or unexplained water loss observations.", "Operational"),
    ("Safety and inspection limitations", "Record access restrictions, visibility limitations, and hazards observed during the inspection.", "Safety"),
]

def build_checklist():
    return [
        {
            "item": item,
            "guidance": guidance,
            "category": category,
            "status": "NOT REVIEWED",
            "notes": ""
        }
        for item, guidance, category in CHECKLIST_ITEMS
    ]
