class FakeConnection:
    def execute(self, sql):
        return {"executed": sql}

conn = FakeConnection()
