"""Schedule conference rooms and allocate shared equipment safely."""

import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any


class RoomScheduler:
    """Manage room reservations, equipment inventory, and conflict logs."""

    def __init__(self) -> None:
        """Initialize an empty schedule and the available equipment stock."""
        self.reservations: dict[int, dict[str, Any]] = {}
        self.equipment_pool = {
            "projector": 2,
            "microphone": 4,
            "webcam": 1,
        }
        self.conflicts: list[str] = []
        self._next_reservation_id = 1

    @staticmethod
    def _parse_time_slot(time_slot: str) -> tuple[int, int]:
        """Parse and validate a slot such as ``09-11``."""
        if not isinstance(time_slot, str):
            raise ValueError("Time slot must be text in HH-HH format.")

        match = re.fullmatch(r"(\d{1,2})\s*-\s*(\d{1,2})", time_slot.strip())
        if match is None:
            raise ValueError(
                "Time slot must use HH-HH format, for example 10-12."
            )

        start_hour, end_hour = (int(value) for value in match.groups())
        if not 0 <= start_hour < 24 or not 0 < end_hour <= 24:
            raise ValueError("Hours must be between 00 and 24.")
        if start_hour >= end_hour:
            raise ValueError("The end hour must be later than the start hour.")
        return start_hour, end_hour

    def _validate_equipment(
        self, equipment_list: list[str] | None
    ) -> tuple[list[str], Counter[str]]:
        """Validate requested equipment and return its names and quantities."""
        if isinstance(equipment_list, str):
            raise ValueError("Equipment must be provided as a list of names.")

        requested_equipment = list(equipment_list or [])
        requested_counts = Counter(requested_equipment)
        unknown_equipment = set(requested_counts) - self.equipment_pool.keys()
        if unknown_equipment:
            names = ", ".join(sorted(unknown_equipment))
            raise ValueError("Unknown equipment: " + names)

        unavailable = [
            f"{name}: requested {quantity}, "
            f"available {self.equipment_pool[name]}"
            for name, quantity in requested_counts.items()
            if quantity > self.equipment_pool[name]
        ]
        if unavailable:
            message = "; ".join(unavailable)
            raise ValueError("Insufficient equipment stock: " + message)
        return requested_equipment, requested_counts

    def _find_room_conflict(
        self, room_id: str, start_hour: int, end_hour: int
    ) -> str | None:
        """Return a message when an existing reservation overlaps this slot."""
        for reservation_id, reservation in self.reservations.items():
            if reservation["room"] != room_id:
                continue
            existing_start, existing_end = self._parse_time_slot(
                reservation["slot"]
            )
            if start_hour < existing_end and existing_start < end_hour:
                slot = f"{start_hour:02d}-{end_hour:02d}"
                return (
                    f"{room_id} is already booked during {slot} "
                    f"(reservation {reservation_id})."
                )
        return None

    @staticmethod
    def slot_hours(time_slot: str) -> int:
        """Return the duration of a valid room time slot in hours."""
        start_hour, end_hour = RoomScheduler._parse_time_slot(time_slot)
        return end_hour - start_hour

    def schedule_room(
        self,
        room_id: str,
        time_slot: str,
        equipment_list: list[str] | None = None,
    ) -> int:
        """Book a room and equipment, rejecting conflicts or shortages."""
        if not isinstance(room_id, str) or not room_id.strip():
            raise ValueError("Room ID must be a non-empty string.")

        start_hour, end_hour = self._parse_time_slot(time_slot)
        normalized_room = room_id.strip()
        normalized_slot = f"{start_hour:02d}-{end_hour:02d}"
        requested_equipment, requested_counts = self._validate_equipment(
            equipment_list
        )

        conflict = self._find_room_conflict(
            normalized_room, start_hour, end_hour
        )
        if conflict:
            self.conflicts.append(conflict)
            raise ValueError(conflict)

        for name, quantity in requested_counts.items():
            self.equipment_pool[name] -= quantity

        reservation_id = self._next_reservation_id
        self.reservations[reservation_id] = {
            "room": normalized_room,
            "slot": normalized_slot,
            "equipment": requested_equipment,
        }
        self._next_reservation_id += 1
        return reservation_id

    def cancel_reservation(self, reservation_id: int) -> bool:
        """Cancel a reservation, restore its equipment, and report success."""
        reservation = self.reservations.pop(reservation_id, None)
        if reservation is None:
            return False

        for name in reservation["equipment"]:
            self.equipment_pool[name] += 1
        return True

    def export_schedule(self, file_path: str | Path = "schedule.json") -> None:
        """Write all reservations as readable UTF-8 JSON."""
        with Path(file_path).open("w", encoding="utf-8") as schedule_file:
            json.dump(self.reservations, schedule_file, indent=2)

    def log_conflicts(self, file_path: str | Path = "conflicts.log") -> None:
        """Append detected room conflicts to a text log without a shell."""
        if not self.conflicts:
            return

        with Path(file_path).open("a", encoding="utf-8") as conflict_file:
            for conflict in self.conflicts:
                timestamp = datetime.now().isoformat(timespec="seconds")
                conflict_file.write(f"{timestamp} {conflict}\n")


def main() -> None:
    """Run a small interactive demonstration of the scheduler."""
    scheduler = RoomScheduler()
    scheduler.schedule_room("Board-1", "09-11")

    try:
        scheduler.schedule_room("Board-1", "10-12")
    except ValueError as error:
        print(f"Booking rejected: {error}")

    huddle_reservation_id = scheduler.schedule_room("Huddle-3", "14-16")
    huddle_slot = scheduler.reservations[huddle_reservation_id]["slot"]
    print("Slot length for Huddle-3:", scheduler.slot_hours(huddle_slot))

    slot = input("Slot for Board-2, like 10-12 (Enter for 10-12): ").strip()
    slot = slot or "10-12"
    try:
        scheduler.schedule_room("Board-2", slot, ["projector", "webcam"])
    except ValueError as error:
        print(f"Could not schedule Board-2: {error}")

    scheduler.export_schedule()
    scheduler.log_conflicts()
    print("Equipment left:", scheduler.equipment_pool)
    print("Reservations:", scheduler.reservations)


if __name__ == "__main__":
    main()
