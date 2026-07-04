from database.db import save_incident, get_all

save_incident(
    "broken-app",
    "Pending",
    "High",
    "ImagePullBackOff detected"
)

print(get_all())