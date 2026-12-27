workers = [
    {"name": "Ahmed", "speciality": "Plumbing", "available": True},
    {"name": "Khalid", "speciality": "Electrical", "available": True},
    {"name": "Salim", "speciality": "Plumbing", "available": False}
]

service = input("Enter required maintenance service: ")

for worker in workers:
    if worker["speciality"].lower() == service.lower():
        if worker["available"]:
            print(worker["name"], "- Available")
        else:
            print(worker["name"], "- Unavailable")
