from sentence_transformers import SentenceTransformer
import numpy as np

# Initialize the model. This will download it on the first run.
# 'all-MiniLM-L6-v2' is a fast and effective model for semantic similarity.
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_text_embedding(text: str) -> np.ndarray:
    """
    Generates a vector embedding for the given text using a Sentence-BERT model.

    Args:
        text: The input string to embed.

    Returns:
        A numpy array representing the vector embedding of the text.
    """
    if not text or not isinstance(text, str):
        raise ValueError("Input text must be a non-empty string.")

    embedding = model.encode(text)
    return embedding

if __name__ == '__main__':
    # Example usage for direct testing of the module
    sample_text = "This is a test sentence to demonstrate the embedding generation."
    embedding_vector = get_text_embedding(sample_text)
    
    print(f"Sample text: '{sample_text}'")
    print(f"Embedding vector shape: {embedding_vector.shape}")
    print(f"Embedding vector (first 5 dimensions): {embedding_vector[:5]}")
    # The dimension of 'all-MiniLM-L6-v2' is 384
    assert embedding_vector.shape == (384,)

    sample_text_2 = "This is another test sentence."
    embedding_vector_2 = get_text_embedding(sample_text_2)
    
    # Calculate cosine similarity
    from numpy.linalg import norm
    cosine_similarity = np.dot(embedding_vector, embedding_vector_2) / (norm(embedding_vector) * norm(embedding_vector_2))
    print(f"\nSimilarity between the two sentences: {cosine_similarity:.4f}")

