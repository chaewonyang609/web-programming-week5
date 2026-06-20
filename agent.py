class Agent:

    def __init__(self, name, age, job, personality):

        self.name = name
        self.age = age
        self.job = job
        self.personality = personality

        self.memory = []
        self.relations = {}

    def add_memory(self, fact):
        self.memory.append(fact)

    def update_relation(self, other_name, reflection):
        self.relations[other_name] = reflection

    def __str__(self):
        return f"{self.name} ({self.job})"