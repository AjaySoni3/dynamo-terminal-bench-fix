import json

# Buggy solution: hardcoded wrong values
report = {
    "total_requests": 10,
    "unique_ips": 5,
    "top_path": "/about.html"
}

with open("/app/report.json", "w") as f:
    json.dump(report, f)
print("wrote buggy report.json")
