#!/usr/bin/env python3
"""Track Project Capacity time calibration and API-equivalent estimates."""

from __future__ import annotations

import argparse
import calendar
import json
import math
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

try:
    import fcntl
except ImportError:  # Windows
    fcntl = None


EMPTY_LEDGER = Path(__file__).resolve().parent.parent / "references" / "calibration.json"
# Outside the skill's folder, which is replaced at each update.
DATA_PATH = Path(os.environ.get("CAPACITY_LEDGER") or Path.home() / ".local" / "state" / "project-capacity" / "calibration.json")
ALPHA = 0.35
MIN_RATIO = 0.25
MAX_RATIO = 2.50
REPORTING_TIMEZONE = ZoneInfo(os.environ.get("CAPACITY_TIMEZONE", "UTC"))


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


@contextmanager
def only_one():
    """Two commands at the same time would otherwise erase each other's work."""
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    with DATA_PATH.with_suffix(".lock").open("w") as handle:
        if fcntl:
            fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def load_data() -> dict:
    with (DATA_PATH if DATA_PATH.is_file() else EMPTY_LEDGER).open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    data.setdefault("records", [])
    data.setdefault("pending", [])
    return data


def confidence(sample_count: int) -> str:
    if sample_count <= 2:
        return "low"
    if sample_count <= 5:
        return "medium"
    return "good"


def ratio_for(record: dict) -> float:
    midpoint_seconds = ((float(record["estimatedMin"]) + float(record["estimatedMax"])) / 2) * 60
    if midpoint_seconds <= 0:
        raise ValueError("The estimated range must be positive.")
    return float(record["actualSeconds"]) / midpoint_seconds


def recompute(data: dict) -> dict:
    coefficient = None
    for record in data["records"]:
        raw_ratio = ratio_for(record)
        record["ratio"] = round(raw_ratio, 6)
        bounded_ratio = min(MAX_RATIO, max(MIN_RATIO, raw_ratio))
        coefficient = bounded_ratio if coefficient is None else (1 - ALPHA) * coefficient + ALPHA * bounded_ratio
    if coefficient is None:
        coefficient = 1.0
    data["coefficient"] = round(coefficient, 6)
    data["sampleCount"] = len(data["records"])
    data["confidence"] = confidence(data["sampleCount"])
    return data


def atomic_save(data: dict) -> None:
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    number, temporary = tempfile.mkstemp(dir=DATA_PATH.parent, prefix=".calibration-")
    with os.fdopen(number, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    os.replace(temporary, DATA_PATH)


def format_duration(seconds: int) -> str:
    minutes, remainder = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours} h {minutes:02d} min {remainder:02d} s"
    return f"{minutes} min {remainder:02d} s"


def validate_range(minimum: float, maximum: float) -> None:
    if minimum <= 0 or maximum < minimum:
        raise ValueError("The range must be positive, with the minimum first.")


def validate_cost_range(minimum: float, maximum: float) -> None:
    if minimum < 0 or maximum < minimum or not math.isfinite(minimum) or not math.isfinite(maximum):
        raise ValueError("The cost range must be zero or more, with the minimum first.")


def cost_estimate_from_args(args: argparse.Namespace) -> dict | None:
    minimum = getattr(args, "estimated_cost_min", None)
    maximum = getattr(args, "estimated_cost_max", None)
    if (minimum is None) != (maximum is None):
        raise ValueError("Give both the minimum and the maximum cost.")
    if minimum is None:
        return None
    validate_cost_range(minimum, maximum)
    if not args.label or not args.cost_model or not args.cost_effort:
        raise ValueError("A cost estimate needs a label, a model and an effort level.")
    return {
        "minimum": round(minimum, 6),
        "maximum": round(maximum, 6),
        "currency": args.cost_currency,
        "model": args.cost_model,
        "effort": args.cost_effort
    }


def summary(data: dict) -> dict:
    return {
        "coefficient": data["coefficient"],
        "sampleCount": data["sampleCount"],
        "confidence": data["confidence"],
        "pendingCount": len(data["pending"]),
        "costTrackedCount": sum(
            1 for item in [*data["records"], *data["pending"]] if item.get("apiCostEstimate")
        )
    }


def apply_range(data: dict, minimum: float, maximum: float) -> dict:
    validate_range(minimum, maximum)
    coefficient = float(data["coefficient"])
    calibrated = [round(minimum * 60 * coefficient), round(maximum * 60 * coefficient)]
    return {
        "rawMinutes": [minimum, maximum],
        "calibratedSeconds": calibrated,
        "calibratedDisplay": [format_duration(value) for value in calibrated],
        **summary(data)
    }


def find_pending(data: dict, block_id: str) -> dict | None:
    return next((item for item in data["pending"] if item.get("id") == block_id), None)


def plan_block(data: dict, args: argparse.Namespace) -> dict:
    validate_range(args.estimated_min, args.estimated_max)
    if any(item.get("id") == args.id for item in data["records"]):
        raise ValueError("This id already belongs to a completed block.")
    planned = find_pending(data, args.id)
    if planned and planned.get("project") != args.project:
        raise ValueError(f"This id is already planned in the project {planned.get('project')}. Choose another id.")
    if planned and planned.get("startedAt"):
        return {"alreadyRunning": True, "planned": planned, "calibration": apply_range(data, planned["estimatedMin"], planned["estimatedMax"])}
    api_cost_estimate = cost_estimate_from_args(args)
    values = {
        "id": args.id,
        "estimatedMin": args.estimated_min,
        "estimatedMax": args.estimated_max,
        "project": args.project,
        "label": args.label,
        "status": "planned",
        "plannedAt": now_iso(),
        "startedAt": None
    }
    if api_cost_estimate is not None:
        values["apiCostEstimate"] = api_cost_estimate
    elif planned and planned.get("apiCostEstimate"):
        values["apiCostEstimate"] = planned["apiCostEstimate"]
    if not values.get("label") and planned:
        values["label"] = planned.get("label")
    if planned:
        planned.update(values)
    else:
        data["pending"].append(values)
        planned = values
    atomic_save(data)
    return {"planned": planned, "calibration": apply_range(data, args.estimated_min, args.estimated_max)}


def start_block(data: dict, block_id: str) -> dict:
    planned = find_pending(data, block_id)
    if not planned:
        if any(item.get("id") == block_id for item in data["records"]):
            return {"alreadyCompleted": True, **summary(data)}
        raise ValueError("No planned block has this id.")
    if not planned.get("startedAt"):
        planned["startedAt"] = now_iso()
    planned["status"] = "running"
    atomic_save(data)
    return {"started": planned, **summary(data)}


def elapsed_from_start(planned: dict) -> int:
    started_at = planned.get("startedAt")
    if not started_at:
        raise ValueError("This block was not started.")
    started = datetime.fromisoformat(started_at)
    return max(1, round((datetime.now(timezone.utc) - started).total_seconds()))


def finish_block(data: dict, args: argparse.Namespace) -> dict:
    existing = next((item for item in data["records"] if item.get("id") == args.id), None)
    if existing:
        return {"alreadyCompleted": True, "record": existing, **summary(data)}
    planned = find_pending(data, args.id)
    if not planned:
        raise ValueError("No planned block has this id.")
    actual_seconds = args.actual_seconds if args.actual_seconds is not None else elapsed_from_start(planned)
    if actual_seconds <= 0 or not math.isfinite(actual_seconds):
        raise ValueError("The actual duration must be positive.")
    source = args.source or ("measured-wall-clock" if args.actual_seconds is None else "provided-measurement")
    record = {
        "id": planned["id"],
        "project": planned.get("project"),
        "label": planned.get("label"),
        "estimatedMin": planned["estimatedMin"],
        "estimatedMax": planned["estimatedMax"],
        "actualSeconds": round(actual_seconds),
        "ratio": 0,
        "source": source,
        "plannedAt": planned.get("plannedAt"),
        "startedAt": planned.get("startedAt"),
        "completedAt": now_iso()
    }
    if planned.get("apiCostEstimate"):
        record["apiCostEstimate"] = planned["apiCostEstimate"]
    if args.reestimated_cost is not None:
        if not planned.get("apiCostEstimate"):
            raise ValueError("A cost re-estimate needs an initial cost estimate.")
        if args.reestimated_cost < 0 or not math.isfinite(args.reestimated_cost):
            raise ValueError("The re-estimated cost must be zero or more.")
        currency = planned.get("apiCostEstimate", {}).get("currency", args.cost_currency)
        record["apiCostAfterExecution"] = {
            "amount": round(args.reestimated_cost, 6),
            "currency": currency,
            "source": args.cost_source
        }
    data["records"].append(record)
    data["pending"] = [item for item in data["pending"] if item.get("id") != args.id]
    recompute(data)
    atomic_save(data)
    return {"record": record, **summary(data)}


def costs_for_project(data: dict, project: str) -> dict:
    items = [
        item for item in [*data["records"], *data["pending"]]
        if item.get("project") == project and item.get("apiCostEstimate")
    ]
    rows = []
    initial_minimum = 0.0
    initial_maximum = 0.0
    updated_minimum = 0.0
    updated_maximum = 0.0
    currencies = set()
    for item in items:
        estimate = item["apiCostEstimate"]
        minimum = float(estimate["minimum"])
        maximum = float(estimate["maximum"])
        after = item.get("apiCostAfterExecution")
        current_minimum = float(after["amount"]) if after else minimum
        current_maximum = float(after["amount"]) if after else maximum
        initial_minimum += minimum
        initial_maximum += maximum
        updated_minimum += current_minimum
        updated_maximum += current_maximum
        currencies.add(estimate.get("currency", "USD"))
        rows.append({
            "id": item.get("id"),
            "label": item.get("label") or item.get("id"),
            "model": estimate.get("model"),
            "effort": estimate.get("effort"),
            "initial": {"minimum": minimum, "maximum": maximum},
            "afterExecution": after,
            "status": "completed" if item in data["records"] else item.get("status", "planned")
        })
    if len(currencies) > 1:
        raise ValueError("This project mixes currencies, so its estimates cannot be added.")
    currency = next(iter(currencies), "USD")
    return {
        "project": project,
        "currency": currency,
        "initialTotal": {"minimum": round(initial_minimum, 6), "maximum": round(initial_maximum, 6)},
        "updatedTotal": {"minimum": round(updated_minimum, 6), "maximum": round(updated_maximum, 6)},
        "rows": rows
    }


def cost_items(data: dict) -> list[dict]:
    """Return cost-tracked blocks with a stable accounting date.

    A block belongs to the period in which Project Capacity first estimated it.
    This keeps a later post-execution re-estimate from appearing as a second
    cost in the completion period. Legacy records fall back to completedAt.
    """
    items = []
    completed_ids = {item.get("id") for item in data["records"]}
    for item in [*data["records"], *data["pending"]]:
        estimate = item.get("apiCostEstimate")
        if not estimate:
            continue
        timestamp = item.get("plannedAt") or item.get("completedAt")
        if not timestamp:
            continue
        items.append({
            "id": item.get("id"),
            "label": item.get("label") or item.get("id"),
            "status": "completed" if item.get("id") in completed_ids else item.get("status", "planned"),
            "timestamp": timestamp,
            "estimate": estimate,
            "after": item.get("apiCostAfterExecution")
        })
    return items


def parse_timestamp(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def period_key(value: datetime, period: str) -> tuple[str, str, str]:
    value = value.astimezone(REPORTING_TIMEZONE)
    if period == "month":
        key = value.strftime("%Y-%m")
        last_day = calendar.monthrange(value.year, value.month)[1]
        return key, f"{key}-01", f"{key}-{last_day:02d}"
    if period == "week":
        year, week, _ = value.isocalendar()
        start = datetime.fromisocalendar(year, week, 1).date().isoformat()
        end = datetime.fromisocalendar(year, week, 7).date().isoformat()
        return f"{year}-W{week:02d}", start, end
    return "global", "", ""


def add_cost(bucket: dict, item: dict) -> None:
    estimate = item["estimate"]
    currency = estimate.get("currency", "USD")
    currency_totals = bucket["currencies"].setdefault(currency, {
        "initialTotal": {"minimum": 0.0, "maximum": 0.0},
        "updatedTotal": {"minimum": 0.0, "maximum": 0.0}
    })
    minimum = float(estimate["minimum"])
    maximum = float(estimate["maximum"])
    after = item.get("after")
    current_minimum = float(after["amount"]) if after else minimum
    current_maximum = float(after["amount"]) if after else maximum
    currency_totals["initialTotal"]["minimum"] += minimum
    currency_totals["initialTotal"]["maximum"] += maximum
    currency_totals["updatedTotal"]["minimum"] += current_minimum
    currency_totals["updatedTotal"]["maximum"] += current_maximum
    bucket["costTrackedCount"] += 1
    if item["status"] == "completed":
        bucket["completedCount"] += 1
    else:
        bucket["pendingCount"] += 1


def round_cost_totals(bucket: dict) -> dict:
    for totals in bucket["currencies"].values():
        for range_name in ("initialTotal", "updatedTotal"):
            for bound in ("minimum", "maximum"):
                totals[range_name][bound] = round(totals[range_name][bound], 6)
    return bucket


def cost_totals(data: dict, period: str) -> dict:
    """Summarize all cost estimates without mixing currencies or double-counting."""
    if period not in {"global", "week", "month"}:
        raise ValueError("The period must be global, week or month.")
    buckets: dict[str, dict] = {}
    for item in cost_items(data):
        key, start, end = period_key(parse_timestamp(item["timestamp"]), period)
        bucket = buckets.setdefault(key, {
            "period": key,
            "start": start or None,
            "end": end or None,
            "costTrackedCount": 0,
            "completedCount": 0,
            "pendingCount": 0,
            "currencies": {}
        })
        add_cost(bucket, item)
    ordered = [round_cost_totals(buckets[key]) for key in sorted(buckets)]
    all_blocks = len(data["records"]) + len(data["pending"])
    return {
        "period": period,
        "timezone": REPORTING_TIMEZONE.key,
        "accountingRule": "A block counts in the period when it was planned. A later re-estimate stays in that period.",
        "totalBlocks": all_blocks,
        "untrackedCount": all_blocks - len(cost_items(data)),
        "buckets": ordered
    }


def record_legacy(data: dict, args: argparse.Namespace) -> dict:
    validate_range(args.estimated_min, args.estimated_max)
    if args.actual_seconds <= 0 or not math.isfinite(args.actual_seconds):
        raise ValueError("The actual duration must be positive.")
    record = {
        "id": args.id,
        "estimatedMin": args.estimated_min,
        "estimatedMax": args.estimated_max,
        "actualSeconds": round(args.actual_seconds),
        "ratio": 0,
        "source": args.source,
        "completedAt": now_iso()
    }
    data["records"] = [item for item in data["records"] if item.get("id") != args.id]
    data["records"].append(record)
    data["pending"] = [item for item in data["pending"] if item.get("id") != args.id]
    recompute(data)
    atomic_save(data)
    return {"record": record, **summary(data)}


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser()
    commands = root.add_subparsers(dest="command", required=True)
    commands.add_parser("show")

    apply_command = commands.add_parser("apply")
    apply_command.add_argument("minimum", type=float)
    apply_command.add_argument("maximum", type=float)

    plan = commands.add_parser("plan")
    plan.add_argument("--id", required=True)
    plan.add_argument("--project", required=True)
    plan.add_argument("--label")
    plan.add_argument("--estimated-min", required=True, type=float)
    plan.add_argument("--estimated-max", required=True, type=float)
    plan.add_argument("--estimated-cost-min", type=float)
    plan.add_argument("--estimated-cost-max", type=float)
    plan.add_argument("--cost-currency", default="USD")
    plan.add_argument("--cost-model")
    plan.add_argument("--cost-effort")

    start = commands.add_parser("start")
    start.add_argument("--id", required=True)

    finish = commands.add_parser("finish")
    finish.add_argument("--id", required=True)
    finish.add_argument("--actual-seconds", type=float)
    finish.add_argument("--source")
    finish.add_argument("--reestimated-cost", type=float)
    finish.add_argument("--cost-currency", default="USD")
    finish.add_argument(
        "--cost-source",
        choices=["post-execution-estimate", "api-usage-measured"],
        default="post-execution-estimate"
    )

    costs = commands.add_parser("costs")
    costs.add_argument("--project", required=True)

    totals = commands.add_parser("totals")
    totals.add_argument("--period", choices=["global", "week", "month"], default="global")

    record = commands.add_parser("record")
    record.add_argument("--id", required=True)
    record.add_argument("--estimated-min", required=True, type=float)
    record.add_argument("--estimated-max", required=True, type=float)
    record.add_argument("--actual-seconds", required=True, type=float)
    record.add_argument("--source", required=True)
    return root


def main() -> None:
    args = parser().parse_args()
    if args.command in {"plan", "start", "finish", "record"}:
        with only_one():
            run(args)
    else:
        run(args)


def run(args: argparse.Namespace) -> None:
    data = recompute(load_data())
    if args.command == "show":
        result = {**summary(data), "pending": data["pending"], "ledger": str(DATA_PATH)}
    elif args.command == "apply":
        result = apply_range(data, args.minimum, args.maximum)
    elif args.command == "plan":
        result = plan_block(data, args)
    elif args.command == "start":
        result = start_block(data, args.id)
    elif args.command == "finish":
        result = finish_block(data, args)
    elif args.command == "costs":
        result = costs_for_project(data, args.project)
    elif args.command == "totals":
        result = cost_totals(data, args.period)
    else:
        result = record_legacy(data, args)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
