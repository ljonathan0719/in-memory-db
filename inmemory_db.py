class InMemoryDB:
    def __init__(self):
        self.db = {}
        self.transaction_stack = []

    def begin(self):
        self.transaction_stack.append({})

    def commit(self):
        if not self.transaction_stack:
            return
        changes = self.transaction_stack.pop()
        if self.transaction_stack:
            for k, v in changes.items():
                self.transaction_stack[-1][k] = v
        else:
            for k, v in changes.items():
                if v is None:
                    self.db.pop(k, None)
                else:
                    self.db[k] = v

    def rollback(self):
        if self.transaction_stack:
            self.transaction_stack.pop()

    def set(self, key, value):
        if self.transaction_stack:
            self.transaction_stack[-1][key] = value
        else:
            self.db[key] = value

    def get(self, key):
        for changes in reversed(self.transaction_stack):
            if key in changes:
                return changes[key]
        return self.db.get(key, None)

    def delete(self, key):
        if self.transaction_stack:
            self.transaction_stack[-1][key] = None
        else:
            self.db.pop(key, None)


if __name__ == "__main__":
    db = InMemoryDB()
    db.set("x", 10)
    print(db.get("x"))
    db.begin()
    db.set("x", 20)
    print(db.get("x"))
    db.rollback()
    print(db.get("x"))
    db.begin()
    db.set("x", 30)
    db.commit()
    print(db.get("x"))
