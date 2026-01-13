import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
SCHEMA_FILE = os.path.join(DATA_DIR, "schema.json")

def load_schema():
    if not os.path.exists(SCHEMA_FILE):
        return {}
    with open(SCHEMA_FILE, "r") as f:
        return json.load(f)

def save_schema(schema):
    with open(SCHEMA_FILE, "w") as f:
        json.dump(schema, f, indent=2)

def table_file(table_name):
    return os.path.join(DATA_DIR, f"{table_name}.json")

# -------- TABLE MANAGEMENT --------

def create_table(name, columns, primary_key=None, unique_keys=None):
    if unique_keys is None:
        unique_keys = []

    schema = load_schema()

    if name in schema:
        raise Exception("Table already exists")

    schema[name] = {
        "columns": columns,
        "primary_key": primary_key,
        "unique_keys": unique_keys
    }
    save_schema(schema)

    with open(table_file(name), "w") as f:
        json.dump([], f)

# -------- ROW OPERATIONS --------

def load_rows(table):
    with open(table_file(table), "r") as f:
        return json.load(f)

def save_rows(table, rows):
    with open(table_file(table), "w") as f:
        json.dump(rows, f, indent=2)

def insert_row(table, row):
    rows = load_rows(table)
    rows.append(row)
    save_rows(table, rows)

def select_all(table):
    return load_rows(table)

def select_where(table, column, value):
    rows = load_rows(table)
    return [r for r in rows if r.get(column) == value]

def delete_where(table, column, value):
    rows = load_rows(table)
    new_rows = [r for r in rows if r.get(column) != value]
    save_rows(table, new_rows)

def update_where(table, column, value, updates):
    rows = load_rows(table)
    for r in rows:
        if r.get(column) == value:
            r.update(updates)
    save_rows(table, rows)
