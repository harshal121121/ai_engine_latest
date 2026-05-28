import hashlib
import json
import os

from config import HASH_CACHE


def generate_file_hash(filepath):

    with open(filepath, "rb") as f:

        file_content = f.read()

    return hashlib.md5(
        file_content
    ).hexdigest()


def load_hash_cache():

    # CACHE FILE DOES NOT EXIST
    if not os.path.exists(HASH_CACHE):

        return {}

    # CACHE FILE EMPTY
    if os.path.getsize(HASH_CACHE) == 0:

        return {}

    try:

        with open(HASH_CACHE, "r") as f:

            return json.load(f)

    except json.JSONDecodeError:

        print("\nInvalid cache JSON detected")
        print("Resetting hash cache...")

        return {}

    except Exception as e:

        print(f"\nError loading hash cache: {e}")

        return {}


def save_hash_cache(cache):

    os.makedirs("cache", exist_ok=True)

    with open(HASH_CACHE, "w") as f:

        json.dump(cache, f, indent=4)