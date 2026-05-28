import os

from services.hash_service import (

    generate_file_hash,

    load_hash_cache,

    save_hash_cache
)

SUPPORTED_EXTENSIONS = [

    ".java",
    ".cpp",
    ".py",
    ".js",
    ".ts"
]

IGNORE_DIRS = {

    ".git",
    "node_modules",
    "build",
    "dist",
    "target",
    "__pycache__"
}


def scan_changed_files(

    repo_path,

    risky_files=None
):

    changed_files = []

    # =========================================
    # LOAD EXISTING GLOBAL CACHE
    # =========================================

    existing_cache = load_hash_cache()

    total_changed = 0

    print(f"\nScanning Repository: {repo_path}")

    for root, dirs, files in os.walk(repo_path):

        dirs[:] = [

            d for d in dirs

            if d not in IGNORE_DIRS
        ]

        for file in files:

            if not file.endswith(
                tuple(SUPPORTED_EXTENSIONS)
            ):
                continue

            # =========================================
            # ONLY PROCESS RISKY FILES
            # =========================================

            if risky_files:

                if file not in risky_files:

                    continue

            filepath = os.path.join(root, file)

            try:

                current_hash = generate_file_hash(
                    filepath
                )

                # =========================================
                # CHECK OLD HASH
                # =========================================

                old_hash = existing_cache.get(
                    filepath
                )

                # =========================================
                # FILE CHANGED
                # =========================================

                if old_hash != current_hash:

                    total_changed += 1

                    with open(

                        filepath,

                        "r",

                        encoding="utf-8",

                        errors="ignore"
                    ) as f:

                        content = f.read()

                    content = content[:1500]

                    changed_files.append({

                        "path": filepath,

                        "content": content
                    })

                # =========================================
                # UPDATE GLOBAL CACHE
                # =========================================

                existing_cache[filepath] = current_hash

            except Exception as e:

                print(
                    f"\nSkipping File: {filepath}"
                )

                print(f"Reason: {e}")

    # =========================================
    # SAVE MERGED CACHE
    # =========================================

    save_hash_cache(existing_cache)

    print(f"\nChanged Files Detected: {total_changed}")

    return changed_files