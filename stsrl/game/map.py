"""Map generation and traversal for Slay the Spire simulation."""

import random
from enum import Enum


class NodeType(Enum):
    MONSTER = "M"
    ELITE = "E"
    REST = "R"
    SHOP = "$"
    EVENT = "?"
    BOSS = "B"
    TREASURE = "T"


class MapNode:
    """A single node on the Spire map."""

    def __init__(self, node_type: NodeType, floor: int, position: int):
        self.node_type = node_type
        self.floor = floor
        self.position = position
        self.children: list["MapNode"] = []

    def __repr__(self):
        return f"MapNode({self.node_type.value}, floor={self.floor}, pos={self.position})"


class SpireMap:
    """Represents the procedurally generated map of the Spire."""

    NUM_FLOORS = 15
    WIDTH = 7

    def __init__(self, seed: int | None = None):
        self.rng = random.Random(seed)
        self.floors: list[list[MapNode]] = []
        self._generate()

    def _generate(self):
        """Generate a map with branching paths across NUM_FLOORS floors."""
        self.floors = []
        for floor in range(self.NUM_FLOORS):
            row = []
            for pos in range(self.WIDTH):
                node_type = self._pick_node_type(floor)
                row.append(MapNode(node_type, floor, pos))
            self.floors.append(row)

        # Boss floor
        boss_floor = [MapNode(NodeType.BOSS, self.NUM_FLOORS, 3)]
        self.floors.append(boss_floor)

    def _pick_node_type(self, floor: int) -> NodeType:
        if floor == 8:
            return NodeType.TREASURE
        if floor == 14:
            return NodeType.REST
        weights = [
            (NodeType.MONSTER, 45),
            (NodeType.EVENT, 22),
            (NodeType.ELITE, 8),
            (NodeType.REST, 12),
            (NodeType.SHOP, 5),
            (NodeType.TREASURE, 8),
        ]
        choices, weights_only = zip(*weights)
        return self.rng.choices(choices, weights=weights_only, k=1)[0]

    def get_available_nodes(self, current_floor: int) -> list[MapNode]:
        """Return reachable nodes from the given floor index."""
        if current_floor >= len(self.floors):
            return []
        return self.floors[current_floor]
