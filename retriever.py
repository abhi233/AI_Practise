
# Dummy retriever (Replace with FAISS or pgvector later)

def retrieve_similar(requirement):
    # Simulated past QA artifacts
    past_data = [
        "Login test case covering valid and invalid credentials",
        "Password validation with boundary cases",
        "API authentication failure handling"
    ]
    return "\n".join(past_data)
