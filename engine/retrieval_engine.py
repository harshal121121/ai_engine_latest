from services.chroma_service import (
    retrieve_context
)


def get_relevant_context(report_summary):

    docs = retrieve_context(

        report_summary,

        top_k=1
    )

    return "\n".join(docs)[:600]