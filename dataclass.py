from dataclasses import dataclass, field

@dataclass
class Document:
    content: str
    metadata: dict = field(default_factory=dict)
    embedding: list = field(default_factory=list)

# Auto-generates __init__, __repr__, __eq__
doc = Document(content="Hello AI", metadata={"source": "web"})
print(doc)
# Output: Document(content='Hello AI', metadata={'source': 'web'}, embedding=[])

# Immutable version
@dataclass(frozen=True)
class ImmutableConfig:
    model_name: str
    temperature: float = 0.7

config = ImmutableConfig(model_name="gpt-4")
# config.temperature = 0.8  # Error! Can't modify frozen dataclass
