import requests
import json

BASE_URL = "http://127.0.0.1:8000"

endpoints = [
    {"method": "GET", "url": "/"},
    {"method": "GET", "url": "/health"},
    {"method": "POST", "url": "/api/supplier/submit_application", "data": {
        "company_name": "Test Company",
        "certifications": ["ISO9001"],
        "component_types": ["capacitors"]
    }},
    {"method": "GET", "url": "/api/supplier/"},
    {"method": "POST", "url": "/api/audit/schedule_audit", "data": {
        "supplier_id": "b9d853ec-43e5-4e15-9622-b67c96b8c090",
        "audit_date": "2025-10-07"
    }},
    {"method": "GET", "url": "/api/audit/"},
    {"method": "POST", "url": "/api/activation/activate", "data": {
        "supplier_id": "b9d853ec-43e5-4e15-9622-b67c96b8c090"
    }},
    {"method": "GET", "url": "/api/activation/"}
]

for ep in endpoints:
    url = BASE_URL + ep["url"]
    try:
        if ep["method"] == "GET":
            r = requests.get(url)
        elif ep["method"] == "POST":
            r = requests.post(url, json=ep.get("data", {}))
        print(f"{ep['method']} {url} => Status: {r.status_code}, Response: {r.text}")
    except Exception as e:
        print(f"Error accessing {url}: {e}")
