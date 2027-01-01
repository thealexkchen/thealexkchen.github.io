"""Executable sample of formal checks over Math Invaders level 1.

This is deliberately a small, auditable verification model. Structural
properties are checked directly against the shipped level data. Combat is an
explicit finite-state abstraction whose assumptions are printed in the report.
"""

from __future__ import annotations

import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pak_reader import parse_pak


ROOT = Path(__file__).resolve().parent
LEVEL_ARCHIVE = ROOT / "PAKS" / "LEVELS" / "LP01.PAK"
LEVEL_ENTRY = "levels\\lp01.lev"
GAME_DATA_ENTRY = "levels\\gamedata.dat"
DIFFICULTIES = ("Easy", "Normal", "Hard")
NONE = {"", "_none"}


def entry_text(archive: Path, suffix: str) -> str:
    payload, entries = parse_pak(archive)
    for entry in entries:
        if entry.name.lower().endswith(suffix.lower()):
            return payload[entry.offset : entry.offset + entry.size].decode("latin1")
    raise KeyError(f"{suffix} not found in {archive}")


def blocks(text: str, heading: str) -> list[str]:
    lines = text.splitlines()
    marker = f"{heading} = "
    starts = [index for index, line in enumerate(lines) if line.startswith(marker)]
    result = []
    for offset, start in enumerate(starts):
        end = starts[offset + 1] if offset + 1 < len(starts) else len(lines)
        result.append("\n".join(lines[start:end]).strip())
    return result


def parse_block(block: str) -> tuple[str, dict[str, str]]:
    lines = block.splitlines()
    category = lines[0].split("=", 1)[1].strip()
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if "=" not in line:
            continue
        _declared_type, raw_value = line.split("=", 1)
        parts = raw_value.strip().split(maxsplit=1)
        if parts:
            fields[parts[0]] = parts[1] if len(parts) == 2 else ""
    return category, fields


def lower_index(
    records: list[tuple[str, dict[str, str]]], category: str
) -> dict[str, dict[str, str]]:
    return {
        fields["Type"].lower(): fields
        for record_category, fields in records
        if record_category == category and fields.get("Type")
    }


@dataclass(frozen=True)
class Weapon:
    index: int
    projectile: str
    damage: int
    fire_rate: int
    ammo_cost: int
    max_ammo: int


@dataclass(frozen=True)
class Enemy:
    name: str
    enemy_type: str
    hit_points: int
    projectile: str
    damage: int
    fire_rate: int


@dataclass(frozen=True)
class EncounterSummary:
    name: str
    enemy_type: str
    phase: int
    start_player_hp: int
    end_player_hp: int
    start_ammo: int
    end_ammo: int
    player_shots: int
    enemy_shots: int
    end_frame: int
    success: bool


@dataclass
class Model:
    level_records: list[tuple[str, dict[str, str]]]
    definitions: list[tuple[str, dict[str, str]]]
    settings: dict[str, str]
    weapons: list[dict[str, str]]
    enemy_definitions: dict[str, dict[str, str]]
    projectile_definitions: dict[str, dict[str, str]]

    @property
    def enemy_instances(self) -> list[dict[str, str]]:
        return [
            fields
            for category, fields in self.level_records
            if category == "Enemy"
        ]


def load_model() -> Model:
    level_text = entry_text(LEVEL_ARCHIVE, LEVEL_ENTRY)
    data_text = entry_text(LEVEL_ARCHIVE, GAME_DATA_ENTRY)
    level_records = [
        parse_block(block) for block in blocks(level_text, "GAMEOBJECT")
    ]
    definitions = [
        parse_block(block) for block in blocks(data_text, "GAMEOBJECT")
    ]
    data_sections = [
        parse_block(block) for block in blocks(data_text, "GAMEDATA")
    ]
    settings = next(fields for category, fields in data_sections if category == "SETTINGS")
    weapons = [fields for category, fields in data_sections if category == "WEAPON"]
    return Model(
        level_records=level_records,
        definitions=definitions,
        settings=settings,
        weapons=weapons,
        enemy_definitions=lower_index(definitions, "Enemy"),
        projectile_definitions=lower_index(definitions, "Projectile"),
    )


def active_on(instance: dict[str, str], difficulty: str) -> bool:
    return instance.get(f"Difficulty_{difficulty}") == "1"


def enemy_from_instance(model: Model, instance: dict[str, str]) -> Enemy:
    enemy_type = instance["Type"]
    definition = model.enemy_definitions[enemy_type.lower()]
    projectile_name = definition["Projectile"]
    projectile = model.projectile_definitions[projectile_name.lower()]
    return Enemy(
        name=instance["Name"],
        enemy_type=enemy_type,
        hit_points=int(definition["Strength"]),
        projectile=projectile_name,
        damage=int(projectile["Strength"]),
        fire_rate=int(definition["Fire_Rate"]),
    )


def weapon_from_index(model: Model, one_based_index: int) -> Weapon:
    definition = model.weapons[one_based_index - 1]
    projectile_name = definition["Projectile"]
    projectile = model.projectile_definitions[projectile_name.lower()]
    return Weapon(
        index=one_based_index,
        projectile=projectile_name,
        damage=int(projectile["Strength"]),
        fire_rate=int(definition["Fire_Rate"]),
        ammo_cost=int(definition["Cost"]),
        max_ammo=int(definition["Max_Ammo"]),
    )


def structural_properties(model: Model) -> list[tuple[str, bool, str]]:
    enemies = model.enemy_instances
    instance_names = [
        fields["Name"].lower()
        for _category, fields in model.level_records
        if fields.get("Name")
    ]
    duplicates = sorted(
        name for name, count in Counter(instance_names).items() if count > 1
    )

    missing_enemy_types = sorted(
        {
            enemy["Type"]
            for enemy in enemies
            if enemy["Type"].lower() not in model.enemy_definitions
        }
    )

    missing_projectiles = []
    invalid_numbers = []
    if not missing_enemy_types:
        for enemy_type in sorted({enemy["Type"] for enemy in enemies}):
            definition = model.enemy_definitions[enemy_type.lower()]
            projectile = definition.get("Projectile", "")
            if projectile.lower() not in NONE and projectile.lower() not in model.projectile_definitions:
                missing_projectiles.append(f"{enemy_type}->{projectile}")
            if int(definition.get("Strength", "0")) <= 0:
                invalid_numbers.append(f"{enemy_type}.Strength")
            if int(definition.get("Fire_Rate", "0")) <= 0:
                invalid_numbers.append(f"{enemy_type}.Fire_Rate")
            if projectile.lower() in model.projectile_definitions:
                projectile_definition = model.projectile_definitions[projectile.lower()]
                if int(projectile_definition.get("Strength", "-1")) < 0:
                    invalid_numbers.append(f"{projectile}.Strength")

    bad_references = []
    known_names = set(instance_names)
    for enemy in enemies:
        for field in ("Chain_To", "Init_On_Death"):
            reference = enemy.get(field, "")
            if reference.lower() not in NONE and reference.lower() not in known_names:
                bad_references.append(f"{enemy.get('Name')}.{field}->{reference}")

    bad_flags = []
    non_monotone = []
    for enemy in enemies:
        flags = [enemy.get(f"Difficulty_{difficulty}") for difficulty in DIFFICULTIES]
        if any(flag not in {"0", "1"} for flag in flags):
            bad_flags.append(enemy.get("Name", "<unnamed>"))
        numeric = [int(flag) for flag in flags if flag in {"0", "1"}]
        if len(numeric) == 3 and not (numeric[0] <= numeric[1] <= numeric[2]):
            non_monotone.append(f"{enemy.get('Name')}:{''.join(map(str, numeric))}")

    bad_chance = [
        enemy.get("Name", "<unnamed>")
        for enemy in enemies
        if not 0 <= int(enemy.get("Chance", "-1")) <= 100
    ]

    return [
        ("S1 unique instance names", not duplicates, ", ".join(duplicates) or "none"),
        (
            "S2 every enemy type resolves",
            not missing_enemy_types,
            ", ".join(missing_enemy_types) or "all resolved",
        ),
        (
            "S3 every enemy projectile resolves",
            not missing_projectiles,
            ", ".join(missing_projectiles) or "all resolved",
        ),
        (
            "S4 enemy event references resolve",
            not bad_references,
            ", ".join(bad_references) or "all resolved",
        ),
        (
            "S5 enemy numeric domains are valid",
            not invalid_numbers and not bad_chance,
            ", ".join(invalid_numbers + bad_chance) or "all in range",
        ),
        (
            "S6 difficulty flags are Boolean",
            not bad_flags,
            ", ".join(bad_flags) or "all Boolean",
        ),
        (
            "S7 enemies are monotone Easy subset Normal subset Hard",
            not non_monotone,
            ", ".join(non_monotone) or "monotone",
        ),
    ]


def simulate_encounter(
    player_hp: int,
    ammo: int,
    enemy: Enemy,
    weapon: Weapon,
    enemy_phase: int,
    max_frames: int = 10_000,
) -> tuple[EncounterSummary, list[str]]:
    enemy_hp = enemy.hit_points
    frame = 0
    player_shots = 0
    enemy_shots = 0
    start_hp = player_hp
    start_ammo = ammo
    trace = []

    while frame <= max_frames and player_hp > 0 and enemy_hp > 0:
        enemy_alive_at_frame_start = enemy_hp > 0
        player_fires = (
            frame % weapon.fire_rate == 0
            and ammo >= weapon.ammo_cost
            and weapon.damage > 0
        )
        enemy_fires = (
            enemy_alive_at_frame_start
            and frame >= enemy_phase
            and (frame - enemy_phase) % enemy.fire_rate == 0
        )

        events = []
        if player_fires:
            old_enemy_hp = enemy_hp
            enemy_hp -= weapon.damage
            ammo -= weapon.ammo_cost
            player_shots += 1
            events.append(f"player shot: enemy {old_enemy_hp}->{max(0, enemy_hp)}")
        if enemy_fires:
            old_player_hp = player_hp
            player_hp -= enemy.damage
            enemy_shots += 1
            events.append(f"enemy shot: player {old_player_hp}->{max(0, player_hp)}")
        if events:
            trace.append(f"frame {frame}: " + "; ".join(events))

        if not player_fires and ammo < weapon.ammo_cost:
            break
        frame += 1

    success = enemy_hp <= 0 and player_hp > 0
    return (
        EncounterSummary(
            name=enemy.name,
            enemy_type=enemy.enemy_type,
            phase=enemy_phase,
            start_player_hp=start_hp,
            end_player_hp=max(0, player_hp),
            start_ammo=start_ammo,
            end_ammo=ammo,
            player_shots=player_shots,
            enemy_shots=enemy_shots,
            end_frame=frame,
            success=success,
        ),
        trace,
    )


def verify_single_encounters(
    enemies: list[Enemy], weapon: Weapon, player_hp: int
) -> tuple[bool, EncounterSummary | None, list[str]]:
    worst: EncounterSummary | None = None
    failing_trace: list[str] = []
    for enemy in enemies:
        for phase in range(enemy.fire_rate):
            summary, trace = simulate_encounter(
                player_hp, weapon.max_ammo, enemy, weapon, phase
            )
            if worst is None or summary.end_player_hp < worst.end_player_hp:
                worst = summary
            if not summary.success:
                return False, summary, trace
    return True, worst, failing_trace


def verify_gauntlet(
    enemies: list[Enemy], weapon: Weapon, player_hp: int
) -> tuple[
    bool,
    bool,
    dict[tuple[int, int], list[EncounterSummary]],
    tuple[list[EncounterSummary], EncounterSummary, list[str]] | None,
    int,
    int,
]:
    # Each state stores one witness path. Merging equal (health, ammo) states is
    # exact because those two values fully determine all future transitions in
    # this abstraction.
    states: dict[tuple[int, int], list[EncounterSummary]] = {
        (player_hp, weapon.max_ammo): []
    }
    first_failure = None
    any_failure = False
    explored_transitions = 0
    maximum_frontier = len(states)

    for enemy in enemies:
        next_states: dict[tuple[int, int], list[EncounterSummary]] = {}
        for (current_hp, current_ammo), path in states.items():
            for phase in range(enemy.fire_rate):
                explored_transitions += 1
                summary, trace = simulate_encounter(
                    current_hp, current_ammo, enemy, weapon, phase
                )
                if summary.success:
                    key = (summary.end_player_hp, summary.end_ammo)
                    next_states.setdefault(key, path + [summary])
                else:
                    any_failure = True
                    if first_failure is None:
                        first_failure = (path, summary, trace)
        states = next_states
        maximum_frontier = max(maximum_frontier, len(states))
        if not states:
            break

    all_phase_schedules_survive = bool(states) and not any_failure
    at_least_one_phase_schedule_survives = bool(states)
    return (
        all_phase_schedules_survive,
        at_least_one_phase_schedule_survives,
        states,
        first_failure,
        explored_transitions,
        maximum_frontier,
    )


def print_counterexample(
    failure: tuple[list[EncounterSummary], EncounterSummary, list[str]]
) -> None:
    completed, final, trace = failure
    print("    counterexample enemy phases:")
    for index, summary in enumerate(completed, 1):
        print(
            f"      {index:2}. {summary.name} ({summary.enemy_type}), "
            f"phase={summary.phase}, HP {summary.start_player_hp}->{summary.end_player_hp}, "
            f"ammo {summary.start_ammo}->{summary.end_ammo}"
        )
    print(
        f"      {len(completed) + 1:2}. {final.name} ({final.enemy_type}), "
        f"phase={final.phase}, HP {final.start_player_hp}->{final.end_player_hp}, "
        f"ammo {final.start_ammo}->{final.end_ammo} [PLAYER DEFEATED]"
    )
    print("    final encounter trace:")
    for line in trace:
        print(f"      {line}")


def main() -> int:
    model = load_model()
    instances = model.enemy_instances
    counts = {
        difficulty: sum(active_on(enemy, difficulty) for enemy in instances)
        for difficulty in DIFFICULTIES
    }
    player_hp = int(model.settings["Max_Strength"]) + int(model.settings["Max_Shield"])
    weapon = weapon_from_index(model, 4)

    print("Math Invaders: executable sample formal verification")
    print("=" * 58)
    print(f"archive: {LEVEL_ARCHIVE}")
    print(f"level: {LEVEL_ENTRY}")
    print(f"shared definitions: {GAME_DATA_ENTRY}")
    print(f"enemy instances: {len(instances)}")
    print(
        "difficulty populations: "
        + ", ".join(f"{difficulty}={counts[difficulty]}" for difficulty in DIFFICULTIES)
    )

    print("\n1. Direct finite structural proof")
    structural = structural_properties(model)
    for name, passed, detail in structural:
        print(f"  [{'PASS' if passed else 'FAIL'}] {name}: {detail}")

    print("\n2. Combat transition-system assumptions")
    print(
        f"  player durability = Max_Strength {model.settings['Max_Strength']} + "
        f"Max_Shield {model.settings['Max_Shield']} = {player_hp}"
    )
    print(
        f"  weapon {weapon.index}: projectile={weapon.projectile}, damage={weapon.damage}, "
        f"fire interval={weapon.fire_rate} frames, ammo cost={weapon.ammo_cost}, "
        f"initial ammo={weapon.max_ammo} (the configured maximum)"
    )
    print("  both combatants fire as soon as their interval permits")
    print("  every shot hits; damage is instantaneous; simultaneous shots both land")
    print("  enemy first-shot phase is nondeterministic over every legal offset")
    print("  encounters are sequential; no healing, pickups, movement, or stunning")

    hard_enemies = [
        enemy_from_instance(model, instance)
        for instance in instances
        if active_on(instance, "Hard")
    ]
    single_passed, worst, trace = verify_single_encounters(
        hard_enemies, weapon, player_hp
    )
    print("\n3. Bounded universal single-enemy property")
    print(
        "  property C1: from full durability/ammo, weapon 4 defeats every LP01 "
        "enemy instance for every legal first-shot phase"
    )
    if single_passed and worst is not None:
        print(
            f"  [PASS] exhaustively checked {sum(enemy.fire_rate for enemy in hard_enemies)} "
            f"enemy-phase states; worst case was {worst.name} ({worst.enemy_type}), "
            f"ending at HP={worst.end_player_hp}, ammo={worst.end_ammo}"
        )
    else:
        print("  [FAIL] counterexample:")
        if worst is not None:
            print(
                f"    {worst.name} ({worst.enemy_type}), phase={worst.phase}, "
                f"HP {worst.start_player_hp}->{worst.end_player_hp}"
            )
        for line in trace:
            print(f"    {line}")

    print("\n4. Exhaustive normal-difficulty gauntlet property")
    normal_enemies = [
        enemy_from_instance(model, instance)
        for instance in instances
        if active_on(instance, "Normal")
    ]
    (
        all_survive,
        some_survive,
        states,
        failure,
        normal_transitions,
        normal_frontier,
    ) = verify_gauntlet(normal_enemies, weapon, player_hp)
    print(
        "  property C2: with no healing or movement, the player survives all "
        "20 normal enemies for every legal enemy first-shot phase schedule"
    )
    if all_survive:
        min_hp = min(hp for hp, _ammo in states)
        print(f"  [PASS] all phase schedules survive; minimum final HP={min_hp}")
    else:
        print("  [FAIL] the negated property is reachable")
        if failure is not None:
            print_counterexample(failure)
    print(
        "  existential companion C3: at least one phase schedule permits survival: "
        f"{'PASS' if some_survive else 'FAIL'}"
    )
    print(
        f"    explicit transitions checked={normal_transitions}, "
        f"maximum merged-state frontier={normal_frontier}"
    )
    if states:
        min_hp = min(hp for hp, _ammo in states)
        max_hp = max(hp for hp, _ammo in states)
        ammo_values = sorted({ammo for _hp, ammo in states})
        print(
            f"    surviving terminal states={len(states)}, final HP range={min_hp}..{max_hp}, "
            f"final ammo={ammo_values[0]}..{ammo_values[-1]}"
        )

    print("\n5. Exhaustive hard-difficulty gauntlet property")
    (
        all_hard_survive,
        some_hard_survive,
        hard_states,
        hard_failure,
        hard_transitions,
        hard_frontier,
    ) = verify_gauntlet(hard_enemies, weapon, player_hp)
    print(
        "  property C4: with no healing or movement, the player survives all "
        "24 hard enemies for every legal enemy first-shot phase schedule"
    )
    if all_hard_survive:
        min_hp = min(hp for hp, _ammo in hard_states)
        print(f"  [PASS] all phase schedules survive; minimum final HP={min_hp}")
    else:
        print("  [FAIL] the negated property is reachable")
        if hard_failure is not None:
            print_counterexample(hard_failure)
    print(
        "  existential companion C5: at least one phase schedule permits survival: "
        f"{'PASS' if some_hard_survive else 'FAIL'}"
    )
    print(
        f"    explicit transitions checked={hard_transitions}, "
        f"maximum merged-state frontier={hard_frontier}"
    )
    if hard_states:
        min_hp = min(hp for hp, _ammo in hard_states)
        max_hp = max(hp for hp, _ammo in hard_states)
        ammo_values = sorted({ammo for _hp, ammo in hard_states})
        print(
            f"    surviving terminal states={len(hard_states)}, "
            f"final HP range={min_hp}..{max_hp}, "
            f"final ammo={ammo_values[0]}..{ammo_values[-1]}"
        )

    all_structural = all(passed for _name, passed, _detail in structural)
    print("\n6. Result boundary")
    print(
        "  These are proofs about the parsed LP01 data and the stated finite combat "
        "abstraction—not a proof that the original x86 implementation follows that abstraction."
    )
    print(
        "  A refinement step would instrument the executable to validate damage, firing, "
        "shield, and scheduling semantics before claiming correspondence."
    )
    return 0 if all_structural and single_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
