def working_systems(systems):
    return [system for system, is_on in systems if is_on]


def broken_systems(systems):
    return [system for system, is_on in systems if not is_on]


def applicable_items(inventory, room, systems):
    return [item for item in inventory
            if item == "tool" and room == "reactor"
            and "reactor" in broken_systems(systems)]


def reactor_messages(levels):
    return [f"Заряд: {p}%" for p in levels if p < 50]
