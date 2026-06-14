# Custom exception
class InvalidAgeError(Exception):
    def __init__(self, age, message="Age must be between 0 and 150"):
        self.message = f"{message}. Got: {age}"
        super().__init__(self.message)

def set_age(age):
    if not isinstance(age, int) or not (0 <= age <= 150):
        raise InvalidAgeError(age)
    return age

for age in [25, -5, 200]:
    try:
        print(f"Age set: {set_age(age)}")
    except InvalidAgeError as e:
        print(f"Error: {e}")

# Retry decorator
import time

def retry(max_attempts=3, delay=0):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
                    if attempt < max_attempts:
                        time.sleep(delay)
            raise RuntimeError("All attempts failed")
        return wrapper
    return decorator

# JSON config validation
import json

class ConfigError(Exception):
    pass

def validate_config(config, required_keys):
    missing = [k for k in required_keys if k not in config]
    if missing:
        raise ConfigError(f"Missing keys: {missing}")
    return True

config = {"host": "localhost", "port": 5432}
try:
    validate_config(config, ["host", "port", "database"])
except ConfigError as e:
    print(f"Config error: {e}")
