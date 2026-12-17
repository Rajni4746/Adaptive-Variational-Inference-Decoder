import csv
from pathlib import Path

p = Path(
    "research_manuscript/06_manuscript/section_source_map.csv"
)

with p.open(newline="") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    rows = list(reader)

updates = {
    "SEC004": ("SRC028", "E066"),
    "SEC006": ("SRC022;SRC025", "E046;E049;E054;E055;E056;E057"),
    "SEC007": (
        "SRC022;SRC023;SRC024;SRC026;SRC027;SRC028",
        "E047;E048;E052;E053;E058;E059;E060;E061;E062;E063;E064;E065;E066"
    ),
    "SEC008": ("SRC025;SRC027;SRC030", "E056;E064;E065;E068"),
    "SEC009": (
        "SRC029;SRC030;SRC031",
        "E057;E067;E068;E069"
    ),
    "SEC010": ("SRC026;SRC027;SRC028", "E060;E064;E065;E066"),
    "SEC011": (
        "SRC025;SRC026;SRC027;SRC029;SRC031",
        "E057;E060;E064;E065;E069"
    ),
    "SEC012": ("SRC026;SRC027;SRC030", "E060;E062;E063;E064;E065;E068")
}

for r in rows:
    sid = r["Section_ID"]

    if sid in updates:
        sources, evidence = updates[sid]

        for field, values in [
            ("Source_ID", sources),
            ("Evidence_ID", evidence)
        ]:
            combined = r[field].split(";") + values.split(";")
            r[field] = ";".join(dict.fromkeys(combined))

    r["Review_Status"] = "PENDING"

with p.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("Manuscript sections:", len(rows))
print("Section-source mapping: UPDATED")
print("Scientific review: PENDING")
