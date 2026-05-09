from app.cv_processor.chunker import chunk_text
from app.cv_processor.embedder import build_vector_store, simple_embed


def test_chunk_text_returns_chunks():
    text = "Python developer " * 80
    chunks = chunk_text(text, chunk_size=100, overlap=20)
    assert len(chunks) > 1
    assert all(len(chunk) <= 100 for chunk in chunks)


def test_simple_embed_shape():
    vector = simple_embed("abc 123")
    assert len(vector) == 4
    assert vector[0] == 7.0


def test_build_vector_store_returns_vectors():
    store = build_vector_store(["one", "two"])
    assert len(store) == 2
    assert "vector" in store[0]
