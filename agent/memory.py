class AgentMemory:
    def __init__(self):
        self.history = []

    def add(self, role, content):
        self.history.append({
            "role": role,
            "content": content
        })

    def get_context(self):
        context = ""

        for item in self.history:
            context += f"{item['role']}: {item['content']}\n"

        return context