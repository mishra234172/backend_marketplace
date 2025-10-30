import json

def validate_against_template(rows, template_json):
    errors = []
    rules = {a["name"]: a for a in json.loads(template_json)}
    for i, row in enumerate(rows, start=1):
        for name, rule in rules.items():
            if rule.get("required") and name not in row:
                errors.append({"row": i, "message": f"Missing {name}"}); continue
            if name not in row: continue
            val = row[name]
            if rule.get("type") == "number":
                try:
                    val = float(val)
                    if val < 0: errors.append({"row": i, "message": f"{name} < 0"})
                except: errors.append({"row": i, "message": f"{name} not numeric"})
            if rule.get("type") == "enum":
                allowed = rule.get("values", [])
                if val not in allowed: errors.append({"row": i, "message": f"{name} '{val}' invalid"})
        if "price" in row and "mrp" in row:
            try:
                if float(row["price"]) > float(row["mrp"]):
                    errors.append({"row": i, "message": f"Price {row['price']} > MRP {row['mrp']}"})
            except: pass
    return {"ok": not errors, "errors": errors}
