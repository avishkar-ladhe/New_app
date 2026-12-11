from dataclasses import dataclass, field
from pathlib import Path
import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
ENTITIES_FILE = ROOT_DIR / "config" / "entities.yaml"

@dataclass(frozen=True)
class Team:
    key: str
    name: str

@dataclass(frozen=True)
class Entity:
    key: str
    name: str
    teams: tuple[Team, ...] = field(default_factory=tuple)
    
    def team(self, key: str) -> Team | None:
        return next((t for t in self.teams if t.key == key), None)
    
def load_entities(path: Path = ENTITIES_FILE) -> list[Entity]:
    with open(path, encoding="utf-8") as fh:
        raw = yaml.safe_load(fh) or {}
    entities = []
    for e in raw.get("entities", []):
        teams = tuple(Team(key=t["key"], name= t.get("name", t["key"])) for t in e.get("teams", []))
        entities.append(
            Entity(
                key=e["key"],
                name=e.get("name", e["key"]),
                teams=teams
            )
        )
    
    keys = [e.key for e in entities]
    if len(keys) != len(set(keys)):
        raise ValueError(f"Duplicate entity keys in {path}")
    return entities

def get_entities(key: str | None, entities: list[Entity] | None = None) -> Entity | None:
    if not key:
        return None
    
    return next((e for e in (entities or load_entities()) if e.key == key), None)