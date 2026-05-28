def chunk_text(text, chunk_size=250):

    text = text[:800]

    chunks = []

    for i in range(0, len(text), chunk_size):

        chunks.append(

            text[i:i + chunk_size]
        )

    return chunks[:1]