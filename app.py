import platform
import datetime

print("Hello from inside a Docker container!")
print(f"Running Python {platform.python_version()} on {platform.system()}")
print(f"Timestamp: {datetime.datetime.now(datetime.timezone.utc).isoformat()}")
