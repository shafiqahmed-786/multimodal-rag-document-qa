def generate_answer(query, contexts):
    """
    Simple extractive QA based on retrieved chunks.
    This avoids external LLM calls and ensures stability.
    """

    if not contexts:
        return "The document does not provide this information."

    answer_parts = []
    sources = set()

    for c in contexts:
        answer_parts.append(c["content"])
        sources.add(f"Page {c['page']} ({c['type']})")

    answer_text = "\n\n".join(answer_parts[:3])

    return (
        f"**Answer (Extracted from document):**\n\n{answer_text}\n\n"
        f"**Sources:** {', '.join(sorted(sources))}"
    )
