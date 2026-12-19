import sqlite3
import re
from pathlib import Path
from difflib import SequenceMatcher

# Database location
DB_PATH = Path(__file__).with_name("chettan_memory.db")


def normalize_text(text):
    """Normalize wording for duplicate checks without changing stored text."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", " ", text)
    words = text.split()

    # Remove common wording that does not change the fact itself.
    boilerplate = {"the", "user", "i", "me", "my", "that", "is", "am"}
    words = [word for word in words if word not in boilerplate]

    # Treat simple grammatical variations as the same word.
    normalized = []
    for word in words:
        if word == "prefers":
            word = "prefer"
        elif word.endswith("s") and len(word) > 4:
            word = word[:-1]
        normalized.append(word)

    return " ".join(normalized)


def is_duplicate(new_text, existing_texts):
    """Return True for exact or very closely matching facts."""
    new_normalized = normalize_text(new_text)

    if not new_normalized:
        return False

    new_words = set(new_normalized.split())

    for existing in existing_texts:
        existing_normalized = normalize_text(existing)

        if new_normalized == existing_normalized:
            return True

        existing_words = set(existing_normalized.split())

        # Catch a shorter/longer restatement when all key words overlap.
        if (
            len(new_words) >= 3
            and len(existing_words) >= 3
            and (new_words.issubset(existing_words)
                 or existing_words.issubset(new_words))
        ):
            return True

        # Catch only very close wording; avoid broad semantic guesses.
        if SequenceMatcher(
            None, new_normalized, existing_normalized
        ).ratio() >= 0.90:
            return True

    return False


# Create memory database and tables
def init_db():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS personal_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fact TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS project_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_name TEXT NOT NULL,
            detail TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Save conversation
def save_message(role, content):
    connection = sqlite3.connect(DB_PATH)
    connection.execute(
        "INSERT INTO messages (role, content) VALUES (?, ?)",
        (role, content)
    )
    connection.commit()
    connection.close()


# Load conversation history
def load_history():
    connection = sqlite3.connect(DB_PATH)
    rows = connection.execute(
        "SELECT role, content FROM messages ORDER BY id DESC LIMIT 10"
    ).fetchall()
    connection.close()
    rows.reverse()

    return [
        {"role": role, "content": content}
        for role, content in rows
    ]


# Save personal fact; return True if saved, False if duplicate
def save_fact(fact):
    connection = sqlite3.connect(DB_PATH)

    rows = connection.execute(
        "SELECT fact FROM personal_memory"
    ).fetchall()
    existing_facts = [row[0] for row in rows]

    if is_duplicate(fact, existing_facts):
        connection.close()
        return False

    connection.execute(
        "INSERT INTO personal_memory (fact) VALUES (?)",
        (fact,)
    )
    connection.commit()
    connection.close()
    return True


# Load personal facts
def load_facts():
    connection = sqlite3.connect(DB_PATH)
    rows = connection.execute(
        "SELECT fact FROM personal_memory ORDER BY id"
    ).fetchall()
    connection.close()
    return [row[0] for row in rows]


# Save project information; return True if saved, False if duplicate
def save_project(project_name, detail):
    connection = sqlite3.connect(DB_PATH)

    rows = connection.execute(
        """
        SELECT detail FROM project_memory
        WHERE LOWER(TRIM(project_name)) = LOWER(TRIM(?))
        """,
        (project_name,)
    ).fetchall()
    existing_details = [row[0] for row in rows]

    if is_duplicate(detail, existing_details):
        connection.close()
        return False

    connection.execute(
        "INSERT INTO project_memory (project_name, detail) VALUES (?, ?)",
        (project_name, detail)
    )
    connection.commit()
    connection.close()
    return True


# Load project information
def load_projects():
    connection = sqlite3.connect(DB_PATH)
    rows = connection.execute(
        "SELECT project_name, detail FROM project_memory ORDER BY id"
    ).fetchall()
    connection.close()
    return rows





# Keep SQLite as the source of truth and ChromaDB as the semantic search index.
def sync_memories_to_vector_db(collection):
    """Index all saved personal and project memories in ChromaDB."""
    connection = sqlite3.connect(DB_PATH)
    personal_rows = connection.execute(
        "SELECT id, fact FROM personal_memory ORDER BY id"
    ).fetchall()
    project_rows = connection.execute(
        "SELECT id, project_name, detail FROM project_memory ORDER BY id"
    ).fetchall()
    connection.close()

    ids = []
    documents = []
    metadatas = []

    for memory_id, fact in personal_rows:
        ids.append(f"personal_{memory_id}")
        documents.append(fact)
        metadatas.append({"type": "PERSONAL", "project_name": ""})

    for memory_id, project_name, detail in project_rows:
        ids.append(f"project_{memory_id}")
        documents.append(f"{project_name}: {detail}")
        metadatas.append({
            "type": "PROJECT",
            "project_name": project_name
        })

    if not documents:
        return 0

    embeddings = []
    for document in documents:
        result = ollama.embed(
            model="nomic-embed-text",
            input=document
        )
        embeddings.append(result["embeddings"][0])

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )
    return len(documents)


def retrieve_memories_semantic(query, collection, limit=5):
    """Find saved memories by meaning using vector similarity."""
    if collection.count() == 0:
        return []

    result = ollama.embed(
        model="nomic-embed-text",
        input=query
    )
    query_embedding = result["embeddings"][0]

    matches = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(limit, collection.count())
    )

    retrieved = []
    documents = matches.get("documents", [[]])[0]
    metadatas = matches.get("metadatas", [[]])[0]
    distances = matches.get("distances", [[]])[0]

    for document, metadata, distance in zip(documents, metadatas, distances):
        retrieved.append({
            "type": metadata.get("type", "MEMORY"),
            "content": document,
            "distance": distance
        })

    return retrieved
