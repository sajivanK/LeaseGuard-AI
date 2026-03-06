def chunk_text(
    text: str,
    max_chunk_size: int = 700,
    min_chunk_size: int = 40
) -> list:
    """
    Splits lease text into semantically meaningful chunks
    suitable for embedding and retrieval.

    Strategy:
    - Normalize text
    - Split by paragraphs
    - Filter very short lines
    - Merge paragraphs up to a max size
    """

    if not text:
        return []

    # Normalize line breaks
    text = text.replace("\r", "\n")

    # Split into paragraphs and remove very short noise
    paragraphs = [
        p.strip()
        for p in text.split("\n")
        if len(p.strip()) >= min_chunk_size
    ]

    # 🔴 Fallback: if nothing survived filtering
    if not paragraphs:
        return [text.strip()]

    chunks = []
    current_chunk = ""

    for para in paragraphs:
        # If adding this paragraph exceeds max size, flush current chunk
        if len(current_chunk) + len(para) > max_chunk_size:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = para
        else:
            current_chunk = f"{current_chunk} {para}" if current_chunk else para

    # Add last chunk
    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks