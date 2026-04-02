import json
import os
import logging

logger = logging.getLogger(__name__)

DEFAULT_PATH = "data/gradebook.json"

def save_data(data, path=DEFAULT_PATH):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            json.dump(data, f, indent=4)
        logger.info("Të dhënat u ruajtën me sukses.")
    except Exception as e:
        logger.error(f"Gabim gjatë ruajtjes: {e}")

def load_data(path=DEFAULT_PATH):
    if not os.path.exists(path):
        logger.info("Skedari nuk u gjet, po fillojmë me të dhëna boshe.")
        return {"students": [], "courses": [], "enrollments": []}
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        logger.error("Gabim në formatin e JSON-it.")
        return {"students": [], "courses": [], "enrollments": []}
