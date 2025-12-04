# In-Memory Transactional Key-Value Database In Python

This project implements a simple in-memory key-value database with support for
single transactions. Keys are strings and values are integers. The database
supports the following operations:

- `begin_transaction()`
- `put(key, value)`
- `get(key)`
- `commit()`
- `rollback()`

The behavior have been defined where `put()` is only
allowed inside a transaction, `get()` always returns the last committed value,
and a single transaction can be committed or rolled back.

## How to Run

### Prerequisites

- Python 3.10+ (any recent Python 3 version should work)

### Running the demo

```bash
python inmemory_db.py
