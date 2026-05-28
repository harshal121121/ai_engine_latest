import json

from services.repo_scanner import (
    scan_changed_files
)

from engine.chunking_engine import (
    chunk_text
)

from services.chroma_service import (
    store_chunks
)


def build_repo_context(

    repo_path,

    report_summary
):

    summary_data = json.loads(
        report_summary
    )

    risky_files = [

        file["file"]

        for file in summary_data.get(
            "riskyFiles", []
        )
    ]

    files = scan_changed_files(

        repo_path,

        risky_files
    )

    chunks = []

    for file in files:

        split_chunks = chunk_text(
            file["content"]
        )

        for chunk in split_chunks:

            chunks.append({

                "path": file["path"],

                "content": chunk
            })

    store_chunks(chunks)

    print(f"\nStored {len(chunks)} optimized chunks")