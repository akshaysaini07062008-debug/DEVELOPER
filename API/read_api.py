
import json

# Read JSON file
with open("sample_api.json", "r") as file:
    data = json.load(file)

# Display student information
print("===== STUDENT API DATA =====")
print("Name:", data["student"]["name"])
print("Course:", data["student"]["course"])
print("Skills:", ", ".join(data["student"]["skills"]))
print("Goal:", data["student"]["goal"])
