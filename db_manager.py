import sqlite3
import os

DB_PATH = "data/llm_explorer.db"

def setup_database():
    """Initializes the database and adds some starting concepts."""
    if not os.path.exists("data"):
        os.makedirs("data")
        
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Stores our simple glossary
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS concepts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            definition TEXT
        )
    ''')
    
    # Stores interaction history
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT,
            response TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Seed data: Fundamental concepts
    seed_concepts = [
        ('Tokenization', 'The process of breaking down text into smaller units (tokens).'),
        ('Embeddings', 'Numerical representations of words/tokens in a high-dimensional space.'),
        ('Attention', 'A mechanism that allows the model to weigh the importance of different tokens in a sequence.'),
        ('Next-Token Prediction', 'The core task of an LLM: guessing what comes next.'),
        ('KV Cache', 'A memory optimization that stores previously computed keys and values to speed up generation.'),
        ('RoPE', 'Rotary Positional Embeddings, a way to help the model understand the order of tokens.'),
        ('Temperature', 'A parameter that controls the randomness of the output (0 is deterministic, 1+ is creative).')
    ]
    
    try:
        cursor.executemany('INSERT OR IGNORE INTO concepts (name, definition) VALUES (?, ?)', seed_concepts)
        conn.commit()
    except Exception as e:
        print(f"Seed error: {e}")
    finally:
        conn.close()

def get_concept(name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT definition FROM concepts WHERE name LIKE ?', (f'%{name}%',))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None

def log_interaction(query, response):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO logs (query, response) VALUES (?, ?)', (query, response))
    conn.commit()
    conn.close()
