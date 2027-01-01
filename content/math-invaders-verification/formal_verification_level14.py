"""Recover and check Math Invaders level 14's room and encounter graph.

This script parses the shipped LP14 room WAD rather than treating the order of
GAMEOBJECT declarations as play order.  The WAD parser is intentionally small
and asserts every boundary it relies on so format mistakes fail loudly.
"""

from __future__ import annotations

import struct
import sys
from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pak_reader import parse_pak


ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "PAKS" / "LEVELS" / "LP14.PAK"
LEVEL_ENTRY = "levels\\lp14.lev"
GAME_DATA_ENTRY = "levels\\gamedata.dat"
WAD_ENTRY = "mazes\\lp14\\rlp14.wad"
SWITCH_MESH_ENTRY = "mazes\\lp14\\wlp14.bsp"
HEADINGS = {"GAMEOBJECT", "ROOMOBJECT", "SWITCHOBJECT", "DOOROBJECT"}
DIFFICULTY = "Normal"
ACCESS_REQUIREMENT = {
    "0": None,
    "1": "red",
    "2": "green",
    "3": "blue",
    "4": "yellow",
    "5": "problem",
}


@dataclass(frozen=True)
class Face:
    index: int
    material: str
    vertices: tuple[tuple[float, float, float], ...]


@dataclass(frozen=True)
class Room:
    name: str
    faces: tuple[Face, ...]
    vertex_count: int
    normal_count: int
    texture_count: int


@dataclass(frozen=True)
class Edge:
    room_a: str
    room_b: str
    material_a: str
    material_b: str

    @property
    def gate(self) -> str:
        materials = {
            value.lower()
            for value in (self.material_a, self.material_b)
            if value.lower() != "passage"
        }
        return sorted(materials)[0] if materials else "passage"


def entry_bytes(archive: Path, suffix: str) -> bytes:
    payload, entries = parse_pak(archive)
    for entry in entries:
        if entry.name.lower().endswith(suffix.lower()):
            return payload[entry.offset : entry.offset + entry.size]
    raise KeyError(f"{suffix} not found in {archive}")


def typed_sections(
    text: str, headings: set[str] = HEADINGS
) -> list[tuple[str, str, dict[str, str]]]:
    """Split the .lev file on every record heading, not only GAMEOBJECT."""
    lines = text.splitlines()
    starts = [
        index
        for index, line in enumerate(lines)
        if " = " in line and line.split("=", 1)[0].strip() in headings
    ]
    result: list[tuple[str, str, dict[str, str]]] = []
    for offset, start in enumerate(starts):
        end = starts[offset + 1] if offset + 1 < len(starts) else len(lines)
        heading, name = (part.strip() for part in lines[start].split("=", 1))
        fields: dict[str, str] = {}
        for line in lines[start + 1 : end]:
            if "=" not in line:
                continue
            _declared_type, raw_value = line.split("=", 1)
            parts = raw_value.strip().split(maxsplit=1)
            if parts:
                fields[parts[0]] = parts[1] if len(parts) == 2 else ""
        result.append((heading, name, fields))
    return result


class Reader:
    def __init__(self, data: bytes):
        self.data = data
        self.offset = 0

    def take(self, size: int) -> bytes:
        result = self.data[self.offset : self.offset + size]
        if len(result) != size:
            raise ValueError(f"truncated read at 0x{self.offset:x}")
        self.offset += size
        return result

    def u16(self) -> int:
        return struct.unpack("<H", self.take(2))[0]

    def u32(self) -> int:
        return struct.unpack("<I", self.take(4))[0]

    def doubles(self, count: int) -> tuple[float, ...]:
        return struct.unpack(f"<{count}d", self.take(8 * count))

    def text(self, size: int) -> str:
        return self.take(size).split(b"\x00", 1)[0].decode("ascii")


def parse_rooms(data: bytes) -> list[Room]:
    reader = Reader(data)
    room_count = reader.u32()
    rooms: list[Room] = []
    for room_number in range(1, room_count + 1):
        name = reader.text(20)
        expected_name = f"ROOM{room_number:03}"
        if name != expected_name:
            raise ValueError(
                f"expected {expected_name} at 0x{reader.offset - 20:x}, got {name!r}"
            )

        vertex_count = reader.u16()
        vertices = []
        for _index in range(vertex_count):
            x, y, z, _texture_u, _texture_v = reader.doubles(5)
            vertices.append((x, y, z))

        normal_count = reader.u16()
        for _index in range(normal_count):
            reader.doubles(3)

        face_count = reader.u16()
        raw_faces: list[tuple[int, int, tuple[int, ...]]] = []
        for _index in range(face_count):
            polygon_size = reader.u16()
            material_index = reader.u16()
            normal_index = reader.u16()
            vertex_indices = tuple(reader.u16() for _ in range(polygon_size))
            if normal_index >= normal_count:
                raise ValueError(f"{name}: bad normal index {normal_index}")
            if any(index >= vertex_count for index in vertex_indices):
                raise ValueError(f"{name}: bad vertex index in {vertex_indices}")
            raw_faces.append((material_index, normal_index, vertex_indices))

        # The compiled room stores one three-word BSP node per polygon.
        bsp_nodes = [tuple(reader.u16() for _ in range(3)) for _ in range(face_count)]
        if any(node[0] == 0 or node[0] > face_count for node in bsp_nodes):
            raise ValueError(f"{name}: malformed BSP nodes")

        texture_count = reader.u16()
        textures = [reader.text(20) for _ in range(texture_count)]
        faces: list[Face] = []
        for index, (material_index, _normal_index, vertex_indices) in enumerate(
            raw_faces
        ):
            if not 1 <= material_index <= texture_count:
                raise ValueError(f"{name}: bad material index {material_index}")
            faces.append(
                Face(
                    index=index,
                    material=textures[material_index - 1],
                    vertices=tuple(vertices[item] for item in vertex_indices),
                )
            )
        rooms.append(
            Room(
                name=name,
                faces=tuple(faces),
                vertex_count=vertex_count,
                normal_count=normal_count,
                texture_count=texture_count,
            )
        )

    if reader.offset != len(data):
        raise ValueError(
            f"WAD parse ended at 0x{reader.offset:x}, file ends at 0x{len(data):x}"
        )
    return rooms


def parse_switch_faces(data: bytes) -> list[Face]:
    """Parse the companion BSP containing the six level switch polygons."""
    reader = Reader(data)
    vertex_count = reader.u16()
    vertices = []
    for _index in range(vertex_count):
        x, y, z, _texture_u, _texture_v = reader.doubles(5)
        vertices.append((x, y, z))

    normal_count = reader.u16()
    for _index in range(normal_count):
        reader.doubles(3)

    face_count = reader.u16()
    raw_faces: list[tuple[int, tuple[int, ...]]] = []
    for _index in range(face_count):
        polygon_size = reader.u16()
        material_index = reader.u16()
        normal_index = reader.u16()
        vertex_indices = tuple(reader.u16() for _ in range(polygon_size))
        if normal_index >= normal_count:
            raise ValueError(f"switch mesh: bad normal index {normal_index}")
        raw_faces.append((material_index, vertex_indices))

    bsp_nodes = [tuple(reader.u16() for _ in range(3)) for _ in range(face_count)]
    if any(node[0] == 0 or node[0] > face_count for node in bsp_nodes):
        raise ValueError("switch mesh: malformed BSP nodes")

    texture_count = reader.u16()
    textures = [reader.text(20) for _ in range(texture_count)]
    if reader.offset != len(data):
        raise ValueError(
            f"switch mesh parse ended at 0x{reader.offset:x}, "
            f"file ends at 0x{len(data):x}"
        )

    result = []
    for index, (material_index, vertex_indices) in enumerate(raw_faces):
        result.append(
            Face(
                index=index,
                material=textures[material_index - 1],
                vertices=tuple(vertices[item] for item in vertex_indices),
            )
        )
    return result


def face_centroid(face: Face) -> tuple[float, float, float]:
    count = len(face.vertices)
    return tuple(sum(point[axis] for point in face.vertices) / count for axis in range(3))


def room_bounds(
    room: Room,
) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    vertices = [point for face in room.faces for point in face.vertices]
    return (
        tuple(min(point[axis] for point in vertices) for axis in range(3)),
        tuple(max(point[axis] for point in vertices) for axis in range(3)),
    )


def switch_room_candidates(face: Face, rooms: list[Room]) -> list[str]:
    """Return rooms whose axis-aligned extent contains the switch centroid."""
    point = face_centroid(face)
    result = []
    for room in rooms:
        low, high = room_bounds(room)
        if all(low[axis] - 1e-4 <= point[axis] <= high[axis] + 1e-4 for axis in range(3)):
            result.append(room.name)
    return result


def point_key(point: tuple[float, float, float]) -> tuple[int, int, int]:
    return tuple(round(value * 10000) for value in point)


def face_key(face: Face) -> tuple[tuple[int, int, int], ...]:
    return tuple(sorted(point_key(point) for point in face.vertices))


def portalish(material: str) -> bool:
    name = material.lower()
    return name == "passage" or name.startswith("door")


def recover_edges(rooms: list[Room]) -> tuple[list[Edge], list[tuple[str, Face]]]:
    by_polygon: dict[
        tuple[tuple[int, int, int], ...], list[tuple[str, Face]]
    ] = defaultdict(list)
    for room in rooms:
        for face in room.faces:
            if portalish(face.material):
                by_polygon[face_key(face)].append((room.name, face))

    edges: list[Edge] = []
    unmatched: list[tuple[str, Face]] = []
    for matches in by_polygon.values():
        if len(matches) == 2 and matches[0][0] != matches[1][0]:
            (room_a, face_a), (room_b, face_b) = matches
            edges.append(
                Edge(room_a, room_b, face_a.material, face_b.material)
            )
        else:
            unmatched.extend(matches)
    return edges, unmatched


def active_on(fields: dict[str, str], difficulty: str = DIFFICULTY) -> bool:
    return fields.get(f"Difficulty_{difficulty}") == "1"


def fixed16(text: str) -> int:
    """Match the executable's signed 16.16 fixed-point representation."""
    return int(Decimal(text) * 65536)


def apply_player_damage(
    strength: int,
    shield: int,
    raw_damage: int,
    shield_factor: int,
) -> tuple[int, int]:
    """Exact baseline transition recovered from executable VA 0x00414DCB.

    This excludes the temporary half-damage and no-damage item flags checked
    before the ordinary shield path.
    """
    absorbed = (raw_damage * shield_factor) >> 16
    if absorbed > shield:
        strength -= raw_damage - shield
        shield = 0
    else:
        shield -= absorbed
        strength -= raw_damage - absorbed
    return max(strength, 0), max(shield, 0)


def combat_definitions(
    data_sections: list[tuple[str, str, dict[str, str]]],
) -> tuple[
    dict[str, str],
    list[dict[str, str]],
    dict[str, dict[str, str]],
    dict[str, dict[str, str]],
]:
    settings = next(
        fields
        for heading, category, fields in data_sections
        if heading == "GAMEDATA" and category == "SETTINGS"
    )
    weapons = [
        fields
        for heading, category, fields in data_sections
        if heading == "GAMEDATA" and category == "WEAPON"
    ]
    enemies = {
        fields["Type"].lower(): fields
        for heading, category, fields in data_sections
        if heading == "GAMEOBJECT"
        and category == "Enemy"
        and fields.get("Type")
    }
    projectiles = {
        fields["Type"].lower(): fields
        for heading, category, fields in data_sections
        if heading == "GAMEOBJECT"
        and category == "Projectile"
        and fields.get("Type")
    }
    return settings, weapons, enemies, projectiles


def permanent_door_names(
    sections: list[tuple[str, str, dict[str, str]]],
) -> set[str]:
    return {
        name.lower()
        for heading, name, fields in sections
        if heading == "DOOROBJECT" and fields.get("Never_Open") == "1"
    }


def simple_distances(
    start: str, edges: list[Edge], permanently_closed: set[str]
) -> dict[str, int]:
    """Shortest-room distance with all non-permanent doors treated as usable."""
    return graph_distances(
        start, traversable_graph(edges, permanently_closed)
    )


def traversable_graph(
    edges: list[Edge], permanently_closed: set[str]
) -> dict[str, set[str]]:
    graph: dict[str, set[str]] = defaultdict(set)
    for edge in edges:
        if edge.gate in permanently_closed:
            continue
        graph[edge.room_a].add(edge.room_b)
        graph[edge.room_b].add(edge.room_a)
    return graph


def graph_distances(
    start: str, graph: dict[str, set[str]]
) -> dict[str, int]:
    distance = {start: 0}
    queue = deque([start])
    while queue:
        room = queue.popleft()
        for neighbor in sorted(graph[room]):
            if neighbor not in distance:
                distance[neighbor] = distance[room] + 1
                queue.append(neighbor)
    return distance


def trigger_route(
    enemy: dict[str, str],
    objects: dict[str, dict[str, str]],
) -> list[dict[str, str]]:
    """Return prerequisite objects followed by the enemy itself."""
    reverse_dependencies = []
    current = enemy
    seen = {enemy["Name"].lower()}
    while current.get("Init_On_Death", "_NONE").lower() != "_none":
        reference = current["Init_On_Death"].lower()
        if reference in seen:
            raise ValueError(f"Init_On_Death cycle involving {reference}")
        if reference not in objects:
            raise ValueError(
                f"{current['Name']}: missing Init_On_Death object {reference}"
            )
        seen.add(reference)
        current = objects[reference]
        reverse_dependencies.append(current)
    return list(reversed(reverse_dependencies)) + [enemy]


def route_distance(
    start: str,
    route: list[dict[str, str]],
    room_distances: dict[str, dict[str, int]],
) -> int | None:
    locations = [start] + [item["Room"] for item in route]
    total = 0
    for source, target in zip(locations, locations[1:]):
        segment = room_distances.get(source, {}).get(target)
        if segment is None:
            return None
        total += segment
    return total


def gated_distances(
    start: str,
    edges: list[Edge],
    sections: list[tuple[str, str, dict[str, str]]],
    switch_faces: list[Face],
    rooms: list[Room],
) -> tuple[dict[str, int], set[str], set[str]]:
    """Explore rooms while tracking keys and switch-opened doors.

    Entering a room means the modeled player can clear its active enemies,
    collect its available pickups, and operate accessible switches.  Access
    type 5 is modeled as a correctly solved math panel.
    """
    graph: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for edge in edges:
        graph[edge.room_a].append((edge.room_b, edge.gate))
        graph[edge.room_b].append((edge.room_a, edge.gate))

    door_definitions = {
        name.lower(): fields
        for heading, name, fields in sections
        if heading == "DOOROBJECT"
    }
    switch_definitions = {
        name.lower(): fields
        for heading, name, fields in sections
        if heading == "SWITCHOBJECT"
    }
    controlled_doors = {
        fields[f"Door{index}"].lower()
        for fields in switch_definitions.values()
        for index in range(1, 7)
        if fields.get(f"Door{index}") not in (None, "_NONE")
    }
    permanent_doors = {
        name
        for name, fields in door_definitions.items()
        if fields.get("Never_Open") == "1"
    }

    switch_rooms: dict[str, set[str]] = defaultdict(set)
    for face in switch_faces:
        candidates = switch_room_candidates(face, rooms)
        if len(candidates) != 1:
            raise ValueError(
                f"{face.material}: expected one switch room, got {candidates}"
            )
        switch_rooms[candidates[0]].add(face.material.lower())

    object_records = [
        (category, fields)
        for heading, category, fields in sections
        if heading == "GAMEOBJECT"
    ]
    active_enemies = {
        fields["Name"].lower(): fields
        for category, fields in object_records
        if category == "Enemy" and active_on(fields)
    }
    room_keys: dict[str, set[str]] = defaultdict(set)
    for category, fields in object_records:
        if category != "Pickup" or not active_on(fields):
            continue
        pickup_type = fields.get("Type", "").lower()
        if pickup_type not in {"keyred", "keygreen", "keyblue", "keyyellow"}:
            continue
        trigger = fields.get("Init_On_Death", "_NONE").lower()
        if trigger != "_none":
            enemy = active_enemies.get(trigger)
            if enemy is None or enemy.get("Room") != fields.get("Room"):
                continue
        room_keys[fields["Room"]].add(pickup_type.removeprefix("key"))

    def close_state(
        room: str, keys: frozenset[str], opened: frozenset[str]
    ) -> tuple[frozenset[str], frozenset[str]]:
        new_keys = set(keys)
        new_opened = set(opened)
        changed = True
        while changed:
            changed = False
            before_keys = len(new_keys)
            before_opened = len(new_opened)
            new_keys.update(room_keys.get(room, set()))
            for switch_name in switch_rooms.get(room, set()):
                definition = switch_definitions[switch_name]
                requirement = ACCESS_REQUIREMENT[definition["Access_Type"]]
                if requirement not in (None, "problem") and requirement not in new_keys:
                    continue
                new_opened.update(
                    definition[f"Door{index}"].lower()
                    for index in range(1, 7)
                    if definition.get(f"Door{index}") not in (None, "_NONE")
                )
            changed = len(new_keys) != before_keys or len(new_opened) != before_opened
        return frozenset(new_keys), frozenset(new_opened)

    initial_keys, initial_opened = close_state(start, frozenset(), frozenset())
    initial_state = (start, initial_keys, initial_opened)
    state_distance = {initial_state: 0}
    room_distance = {start: 0}
    all_keys = set(initial_keys)
    all_opened = set(initial_opened)
    queue = deque([initial_state])
    while queue:
        room, keys, opened = queue.popleft()
        current_distance = state_distance[(room, keys, opened)]
        for neighbor, gate in graph[room]:
            if gate in permanent_doors:
                continue
            if gate in controlled_doors and gate not in opened:
                continue
            next_keys, next_opened = close_state(neighbor, keys, opened)
            next_state = (neighbor, next_keys, next_opened)
            if next_state in state_distance:
                continue
            state_distance[next_state] = current_distance + 1
            room_distance[neighbor] = min(
                room_distance.get(neighbor, current_distance + 1),
                current_distance + 1,
            )
            all_keys.update(next_keys)
            all_opened.update(next_opened)
            queue.append(next_state)

    return room_distance, all_keys, all_opened


def main() -> int:
    level_text = entry_bytes(ARCHIVE, LEVEL_ENTRY).decode("latin1")
    sections = typed_sections(level_text)
    game_data_text = entry_bytes(ARCHIVE, GAME_DATA_ENTRY).decode("latin1")
    data_sections = typed_sections(game_data_text, {"GAMEOBJECT", "GAMEDATA"})
    rooms = parse_rooms(entry_bytes(ARCHIVE, WAD_ENTRY))
    switch_faces = parse_switch_faces(entry_bytes(ARCHIVE, SWITCH_MESH_ENTRY))
    edges, unmatched = recover_edges(rooms)

    game_objects = [
        fields for heading, _category, fields in sections if heading == "GAMEOBJECT"
    ]
    player = next(fields for fields in game_objects if fields.get("Name") == "PlayerObject")
    start_room = player["Room"]
    permanently_closed = permanent_door_names(sections)
    graph = traversable_graph(edges, permanently_closed)
    distance = graph_distances(start_room, graph)
    room_distances = {
        room.name: graph_distances(room.name, graph)
        for room in rooms
    }
    strong_distance, acquired_keys, opened_doors = gated_distances(
        start_room, edges, sections, switch_faces, rooms
    )
    enemies = [
        fields
        for heading, category, fields in sections
        if heading == "GAMEOBJECT"
        and category == "Enemy"
        and active_on(fields)
    ]
    active_objects = {
        fields["Name"].lower(): fields
        for heading, _category, fields in sections
        if heading == "GAMEOBJECT"
        and fields.get("Name")
        and (
            active_on(fields)
            or not any(key.startswith("Difficulty_") for key in fields)
        )
    }

    encounter_layers: dict[int, list[dict[str, str]]] = defaultdict(list)
    enemy_routes: dict[str, list[dict[str, str]]] = {}
    unreachable: list[dict[str, str]] = []
    for enemy in enemies:
        route = trigger_route(enemy, active_objects)
        enemy_routes[enemy["Name"].lower()] = route
        encounter_distance = route_distance(start_room, route, room_distances)
        if encounter_distance is not None:
            encounter_layers[encounter_distance].append(enemy)
        else:
            unreachable.append(enemy)

    gate_counts = Counter(edge.gate for edge in edges)

    settings, weapons, enemy_definitions, projectile_definitions = combat_definitions(
        data_sections
    )
    weapon4 = weapons[3]
    weapon4_projectile = projectile_definitions[weapon4["Projectile"].lower()]
    acyb = enemy_definitions["acyb"]
    acyb_projectile = projectile_definitions[acyb["Projectile"].lower()]
    shield_factor = fixed16(settings["Shield_Factor"])
    one_enemy_hit = apply_player_damage(
        int(settings["Max_Strength"]),
        int(settings["Max_Shield"]),
        int(acyb_projectile["Strength"]),
        shield_factor,
    )
    acyb_hits_to_kill = (
        int(acyb["Strength"]) + int(weapon4_projectile["Strength"]) - 1
    ) // int(weapon4_projectile["Strength"])
    weapon4_ammo_after_kill = int(weapon4["Max_Ammo"]) - (
        acyb_hits_to_kill * int(weapon4["Cost"])
    )
    unreachable_rooms = sorted(set(room.name for room in rooms) - set(distance))

    report = {
        "level": 14,
        "difficulty": DIFFICULTY,
        "start_room": start_room,
        "rooms": len(rooms),
        "room_faces": sum(len(room.faces) for room in rooms),
        "matched_edges": len(edges),
        "unmatched_portal_faces": len(unmatched),
        "gate_counts": dict(sorted(gate_counts.items())),
        "permanently_closed_doors": sorted(permanently_closed),
        "reachable_rooms": len(distance),
        "unreachable_rooms": unreachable_rooms,
        "exit_room": "ROOM099",
        "exit_distance": distance.get("ROOM099"),
        "strong_switch_lock_model": {
            "reachable_rooms": len(strong_distance),
            "exit_reachable": "ROOM099" in strong_distance,
            "acquired_keys": sorted(acquired_keys),
            "opened_controlled_doors": sorted(opened_doors),
            "status": "rejected: it makes the shipped exit unreachable",
        },
        "normal_enemies": len(enemies),
        "reachable_normal_enemies": sum(
            len(layer) for layer in encounter_layers.values()
        ),
        "unreachable_normal_enemies": [
            {"name": item["Name"], "type": item["Type"], "room": item["Room"]}
            for item in unreachable
        ],
        "encounter_layers": {
            str(layer): [
                {
                    "name": item["Name"],
                    "type": item["Type"],
                    "room": item["Room"],
                    "room_distance": distance[item["Room"]],
                    "prerequisites": [
                        dependency["Name"]
                        for dependency in enemy_routes[item["Name"].lower()][:-1]
                    ],
                }
                for item in sorted(
                    values, key=lambda value: (value["Room"], value["Name"].lower())
                )
            ]
            for layer, values in sorted(encounter_layers.items())
        },
        "edges": [asdict(edge) | {"gate": edge.gate} for edge in edges],
        "switch_candidates": [
            {
                "face": face.index,
                "material": face.material,
                "rooms": switch_room_candidates(face, rooms),
            }
            for face in switch_faces
        ],
        "unmatched": [
            {"room": room, "face": face.index, "material": face.material}
            for room, face in unmatched
        ],
        "controlled_fight": {
            "enemy": "ac23",
            "enemy_type": "Acyb",
            "room": "ROOM037",
            "enemy_strength": int(acyb["Strength"]),
            "enemy_fire_rate": int(acyb["Fire_Rate"]),
            "enemy_fire_frame": int(acyb["Fire_Frame"]),
            "enemy_projectile_damage": int(acyb_projectile["Strength"]),
            "weapon": 4,
            "weapon_projectile_damage": int(weapon4_projectile["Strength"]),
            "weapon_cost": int(weapon4["Cost"]),
            "weapon_fire_rate": int(weapon4["Fire_Rate"]),
            "hits_to_kill": acyb_hits_to_kill,
            "ammo_start": int(weapon4["Max_Ammo"]),
            "ammo_after_two_successful_shots": weapon4_ammo_after_kill,
            "shield_factor_fixed16": shield_factor,
            "player_after_one_enemy_hit": {
                "strength": one_enemy_hit[0],
                "shield": one_enemy_hit[1],
            },
        },
    }

    # Checked properties: any format/topology drift or combat-semantic mismatch
    # makes this executable artifact fail rather than silently changing its claim.
    assert len(rooms) == 110
    assert len(edges) == 135
    assert not unmatched
    assert len(distance) == 103
    assert distance["ROOM099"] == 14
    assert not unreachable
    assert len(enemies) == 42
    assert permanently_closed == {
        "door-never",
        "door_01_setka",
        "door_09_black",
        "door_window",
    }
    assert shield_factor == 58982
    assert one_enemy_hit == (98, 192)
    assert acyb_hits_to_kill == 2
    assert weapon4_ammo_after_kill == 392

    print("Math Invaders level 14 room-graph recovery")
    print(f"  parsed {len(rooms)} rooms and {report['room_faces']} polygons")
    print(f"  paired {len(edges)} room edges")
    print(f"  unmatched portal/door faces: {len(unmatched)}")
    print(f"  start room: {start_room}")
    print(
        f"  reachable play graph: {len(distance)}/{len(rooms)} rooms, "
        f"{report['reachable_normal_enemies']}/{len(enemies)} normal enemies"
    )
    print(
        f"  exit ROOM099: distance {distance.get('ROOM099', 'unreachable')}; "
        f"unreachable rooms: {', '.join(unreachable_rooms)}"
    )
    print(
        "  rejected stronger switch-lock interpretation: "
        f"{len(strong_distance)}/{len(rooms)} rooms and exit unreachable"
    )
    print("  gate counts:")
    for gate, count in sorted(gate_counts.items()):
        print(f"    {gate}: {count}")
    print("  switch room candidates from world coordinates:")
    for face in switch_faces:
        print(
            f"    {face.material}: "
            f"{', '.join(switch_room_candidates(face, rooms)) or '(none)'}"
        )
    print(
        "  encounter layers (minimum portal traversals satisfying "
        "Init_On_Death, not declaration order):"
    )
    for layer, values in sorted(encounter_layers.items()):
        summary = ", ".join(
            (
                f"{item['Name']}:{item['Type']}@{item['Room']}"
                + (
                    "<-"
                    + "<-".join(
                        dependency["Name"]
                        for dependency in enemy_routes[item["Name"].lower()][:-1]
                    )
                    if len(enemy_routes[item["Name"].lower()]) > 1
                    else ""
                )
            )
            for item in sorted(
                values, key=lambda value: (value["Room"], value["Name"].lower())
            )
        )
        print(f"    {layer}: {summary or '(no enemies)'}")
    print("  controlled ROOM037 Acyb fight (executable-confirmed arithmetic):")
    print(
        f"    weapon 4: {acyb_hits_to_kill} successful hits, "
        f"ammo {weapon4['Max_Ammo']} -> {weapon4_ammo_after_kill}"
    )
    print(
        f"    one Acyb hit: strength {settings['Max_Strength']} -> {one_enemy_hit[0]}, "
        f"shield {settings['Max_Shield']} -> {one_enemy_hit[1]}"
    )
    print(
        f"    enemy firing phase: cooldown {acyb['Fire_Rate']}, "
        f"spawn at animation frame {int(acyb['Fire_Frame']) - 1} "
        f"(stored Fire_Frame={acyb['Fire_Frame']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
