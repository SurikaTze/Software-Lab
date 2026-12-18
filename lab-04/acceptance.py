"""Виконувана приймальна модель для варіанта 13: Екскурсія кампусом."""
from collections import defaultdict
from dataclasses import dataclass, field


@dataclass(frozen=True)
class TourRequest:
    id: str
    participants: int
    route_available: bool | None   # True=доступний, False=закритий, None=невідомий (ручна перевірка)
    slot: str = "10:00"            # часовий слот для розведення двох груп


@dataclass
class CampusTourDesk:
    max_participants: int = 12
    accepted: dict[str, TourRequest] = field(default_factory=dict)
    pending_manual: dict[str, TourRequest] = field(default_factory=dict)
    audit_log: list[str] = field(default_factory=list)

    def slot_load(self, slot: str) -> int:
        return sum(r.participants for r in self.accepted.values() if r.slot == slot)

    def decide(self, req: TourRequest) -> str:
        if not isinstance(req.id, str) or not req.id.strip():
            return "invalid-id"
        if isinstance(req.participants, bool) or not isinstance(req.participants, int) or req.participants < 1:
            return "invalid-participants"
        if req.route_available is not None and not isinstance(req.route_available, bool):
            return "invalid-route-flag"
        if req.id in self.accepted:
            return "duplicate-retry" if self.accepted[req.id] == req else "id-conflict"
        if req.participants > self.max_participants:
            return "group-too-large"
        if req.route_available is None:
            return "manual-review"
        if req.route_available is False:
            return "route-unavailable"
        if self.slot_load(req.slot) + req.participants > self.max_participants:
            return "slot-full"
        return "accepted"

    def submit(self, req: TourRequest) -> str:
        decision = self.decide(req)
        if decision == "accepted":
            self.accepted[req.id] = req
        elif decision == "manual-review":
            self.pending_manual[req.id] = req
        self.audit_log.append(f"{req.id}:p={req.participants}:route={req.route_available}:slot={req.slot}->{decision}")
        return decision


def scenarios():
    # Контрольний сценарій: макс 12; 12 + доступна -> accepted; 13 -> ні; невідомий -> manual-review
    desk = CampusTourDesk(max_participants=12)
    yield "T01", "R1", desk.submit(TourRequest("", 5, True)), "invalid-id"
    yield "T02", "R1", desk.submit(TourRequest("X1", 0, True)), "invalid-participants"

    t12 = TourRequest("G12", 12, True, slot="10:00")
    yield "T03", "R2", desk.submit(t12), "accepted"
    yield "T04", "R2", desk.submit(TourRequest("G13", 13, True, slot="12:00")), "group-too-large"
    yield "T05", "R3", desk.submit(TourRequest("G_UNK", 8, None, slot="12:00")), "manual-review"
    yield "T06", "R3", desk.submit(TourRequest("G_CLOSED", 6, False, slot="12:00")), "route-unavailable"

    # Повтор і конфлікт ID + перевірка черги ручної перевірки
    yield "T07", "R4", desk.submit(t12), "duplicate-retry"
    yield "T08", "R4", desk.submit(TourRequest("G12", 10, True, slot="10:00")), "id-conflict"
    yield "T09", "R4", (len(desk.accepted), len(desk.pending_manual)), (1, 1)

    # Обов'язковий експеримент: дві групи (8 і 6 учасників) та їхнє розведення по слотах
    exp_desk = CampusTourDesk(max_participants=12)
    yield "T10", "R5", exp_desk.submit(TourRequest("GRP1", 8, True, slot="10:00")), "accepted"
    # Друга група 6 учасників у той самий слот 10:00 (8 + 6 = 14 > 12) відхиляється
    yield "T11", "R5", exp_desk.submit(TourRequest("GRP2", 6, True, slot="10:00")), "slot-full"
    # Розведення другої групи на слот 12:00 -> допускається
    yield "T12", "R5", exp_desk.submit(TourRequest("GRP2", 6, True, slot="12:00")), "accepted"
    yield "T13", "R6", len(desk.audit_log) == 8, True


def trace(requirements: set[str], tests: list[tuple[str, str, object, object]]) -> dict[str, list[str]]:
    edges: dict[str, set[str]] = defaultdict(set)
    for test_id, targets, *_ in tests:
        for key in targets.split(","):
            if key not in requirements:
                raise ValueError(f"{test_id}: невідома вимога {key}")
            edges[key].add(test_id)
    return {r: sorted(edges[r]) for r in sorted(requirements)}


if __name__ == "__main__":
    cases = list(scenarios())
    for test_id, req, got, expected in cases:
        print(f"{test_id} | {req} | {got} | {expected}")
        assert got == expected, f"{test_id}: очікувалось {expected!r}, отримано {got!r}"
    coverage = trace({"R1", "R2", "R3", "R4", "R5", "R6"}, cases)
    assert all(coverage.values()), "Не всі вимоги покрито тестами"
    print("Trace:", coverage)
    print("усі приймальні перевірки пройдено")
