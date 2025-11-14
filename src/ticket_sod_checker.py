"""Evaluate SAP SoD conflicts per ticket and generate reports."""

from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterable, List, Set, Tuple

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
REPORTS_DIR = PROJECT_ROOT / "reports"


REQUIRED_TICKET_COLUMNS = {
    "ticket_id",
    "request_type",
    "module",
    "user_id",
    "priority",
    "status",
    "created_at",
    "resolved_at",
    "requester",
    "short_description",
    "sla_breached",
    "reopened",
    "approval_status",
    "sod_flagged",
}

REQUIRED_ASSIGNMENT_COLUMNS = {
    "user_id",
    "role_id",
    "assignment_type",
    "assignment_start",
    "assignment_end",
}

REQUIRED_ACCESS_CHANGE_COLUMNS = {
    "change_id",
    "ticket_id",
    "user_id",
    "change_type",
    "role_id",
    "old_value",
    "new_value",
    "changed_at",
}

REQUIRED_SOD_COLUMNS = {
    "rule_id",
    "conflict_name",
    "role_set_1",
    "role_set_2",
    "risk_level",
    "description",
}

ROLE_CHANGE_REQUEST_TYPES = {"New Hire", "Role Add", "Transfer"}


def load_data() -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load required datasets from disk."""
    tickets_path = DATA_DIR / "tickets.csv"
    assignments_path = DATA_DIR / "user_role_assignments.csv"
    access_changes_path = DATA_DIR / "access_changes.csv"
    sod_rules_path = DATA_DIR / "sod_rules.csv"

    for path in (tickets_path, assignments_path, access_changes_path, sod_rules_path):
        if not path.exists():
            raise FileNotFoundError(f"Missing required data file: {path}")

    tickets = pd.read_csv(
        tickets_path,
        parse_dates=["created_at", "resolved_at"],
    )
    assignments = pd.read_csv(
        assignments_path,
        parse_dates=["assignment_start", "assignment_end"],
    )
    access_changes = pd.read_csv(
        access_changes_path,
        parse_dates=["changed_at"],
    )
    sod_rules = pd.read_csv(sod_rules_path)

    _validate_columns(tickets, REQUIRED_TICKET_COLUMNS, "tickets.csv")
    _validate_columns(assignments, REQUIRED_ASSIGNMENT_COLUMNS, "user_role_assignments.csv")
    _validate_columns(access_changes, REQUIRED_ACCESS_CHANGE_COLUMNS, "access_changes.csv")
    _validate_columns(sod_rules, REQUIRED_SOD_COLUMNS, "sod_rules.csv")

    return tickets, assignments, access_changes, sod_rules


def _validate_columns(df: pd.DataFrame, required: Set[str], source_name: str) -> None:
    missing = required - set(df.columns)
    if missing:
        raise ValueError(
            f"{source_name} is missing required columns: {', '.join(sorted(missing))}"
        )


def build_baseline_roles(assignments: pd.DataFrame) -> Dict[str, Set[str]]:
    """Build active baseline role set per user."""
    active_assignments = assignments[
        assignments["assignment_end"].isna() | (assignments["assignment_end"] > pd.Timestamp.now())
    ]
    baseline: Dict[str, Set[str]] = defaultdict(set)
    for row in active_assignments.itertuples(index=False):
        baseline[str(row.user_id)].add(str(row.role_id))
    return baseline


def compute_post_ticket_roles(
    tickets: pd.DataFrame,
    access_changes: pd.DataFrame,
    baseline_roles: Dict[str, Set[str]],
) -> Dict[str, Set[str]]:
    """Compute post-ticket role set for each relevant ticket."""
    relevant_tickets = tickets[tickets["request_type"].isin(ROLE_CHANGE_REQUEST_TYPES)].copy()
    post_roles: Dict[str, Set[str]] = {}

    changes_by_ticket = {
        str(ticket_id): group.sort_values("changed_at")
        for ticket_id, group in access_changes.groupby("ticket_id")
    }

    for row in relevant_tickets.itertuples(index=False):
        ticket_id = str(row.ticket_id)
        user_id = str(row.user_id)
        roles = set(baseline_roles.get(user_id, set()))
        ticket_changes = changes_by_ticket.get(ticket_id)
        if ticket_changes is not None:
            for change in ticket_changes.itertuples(index=False):
                if str(change.user_id) != user_id:
                    # Defensive: skip mismatched records
                    continue
                role_id = str(change.role_id) if pd.notna(change.role_id) else None
                if change.change_type == "AddRole" and role_id:
                    roles.add(role_id)
                elif change.change_type == "RemoveRole" and role_id:
                    roles.discard(role_id)
        post_roles[ticket_id] = roles
    return post_roles


def evaluate_sod(
    tickets: pd.DataFrame,
    sod_rules: pd.DataFrame,
    post_ticket_roles: Dict[str, Set[str]],
) -> pd.DataFrame:
    """Evaluate SoD conflicts and return detailed results."""
    results: List[dict] = []
    relevant_tickets = tickets[tickets["ticket_id"].astype(str).isin(post_ticket_roles.keys())]

    parsed_rules = [
        (
            str(row.rule_id),
            row.conflict_name,
            _parse_role_set(row.role_set_1),
            _parse_role_set(row.role_set_2),
            row.risk_level,
        )
        for row in sod_rules.itertuples(index=False)
    ]

    for ticket in relevant_tickets.itertuples(index=False):
        ticket_id = str(ticket.ticket_id)
        roles = post_ticket_roles.get(ticket_id, set())
        if not roles:
            continue
        for rule_id, conflict_name, roles_1, roles_2, risk_level in parsed_rules:
            if _is_conflict(roles, roles_1, roles_2):
                results.append(
                    {
                        "ticket_id": ticket_id,
                        "user_id": str(ticket.user_id),
                        "request_type": ticket.request_type,
                        "rule_id": rule_id,
                        "conflict_name": conflict_name,
                        "risk_level": risk_level,
                    }
                )

    return pd.DataFrame(results)


def _parse_role_set(value: str) -> Set[str] | str:
    value = (value or "").strip()
    if not value:
        return set()
    if value == "*":
        return "*"
    return {part.strip() for part in value.split(",") if part.strip()}


def _is_conflict(user_roles: Set[str], roles_1: Set[str] | str, roles_2: Set[str] | str) -> bool:
    """Determine if the user's role set violates a rule."""
    has_first = True
    has_second = True

    if roles_1 != "*":
        has_first = bool(user_roles & roles_1)
    if roles_2 != "*":
        has_second = bool(user_roles & roles_2)

    if roles_1 == "*" and roles_2 == "*":
        return bool(user_roles)

    return has_first and has_second


def summarize_results(sod_results: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Produce summary tables from detailed SoD results."""
    if sod_results.empty:
        return pd.DataFrame(columns=["request_type", "risk_level", "ticket_count"]), pd.DataFrame(
            columns=["user_id", "total_sod_conflicts"]
        )

    summary = (
        sod_results.groupby(["request_type", "risk_level"])
        .agg(ticket_count=("ticket_id", "nunique"))
        .reset_index()
        .sort_values(["ticket_count", "risk_level"], ascending=[False, True])
    )

    top_users = (
        sod_results.groupby("user_id")
        .agg(total_sod_conflicts=("ticket_id", "nunique"))
        .reset_index()
        .sort_values("total_sod_conflicts", ascending=False)
    )

    return summary, top_users


def write_markdown_report(
    summary: pd.DataFrame, top_users: pd.DataFrame, output_path: Path
) -> None:
    """Write SoD summary markdown report."""
    lines = ["# SAP SoD Ticket Summary", ""]
    lines.append("## SoD-Flagged Tickets by Request Type and Risk Level")
    lines.extend(_markdown_table(summary, ["Request Type", "Risk Level", "Ticket Count"]))

    lines.append("## Top Users with SoD-Flagged Requests")
    lines.extend(_markdown_table(top_users, ["User ID", "Total SoD Conflicts"]))

    if summary.empty:
        insights = [
            "- No SoD conflicts were detected for the targeted ticket types.",
        ]
    else:
        insights = [
            "- Focus remediation on high-risk conflicts first.",
            "- Review top impacted users for potential role cleanup.",
        ]
    lines.append("## Key Insights")
    lines.extend(insights)

    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _markdown_table(df: pd.DataFrame, headers: List[str]) -> List[str]:
    if df.empty:
        return ["_No data available._", ""]
    df_to_print = df.copy()
    df_to_print.columns = headers
    header = " | ".join(df_to_print.columns)
    separator = " | ".join(["---"] * len(df_to_print.columns))
    rows = [" | ".join(map(str, row)) for row in df_to_print.itertuples(index=False)]
    return [header, separator, *rows, ""]


def write_tickets_with_sod(
    tickets: pd.DataFrame, sod_results: pd.DataFrame, output_path: Path
) -> None:
    """Write tickets with updated sod_flagged column."""
    tickets_with_sod = tickets.copy()
    flagged_ticket_ids = set(sod_results["ticket_id"]) if not sod_results.empty else set()
    tickets_with_sod["sod_flagged"] = tickets_with_sod["ticket_id"].astype(str).apply(
        lambda tid: "Yes" if tid in flagged_ticket_ids else "No"
    )
    tickets_with_sod.to_csv(output_path, index=False)


def ensure_reports_dir() -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    ensure_reports_dir()
    tickets, assignments, access_changes, sod_rules = load_data()
    baseline_roles = build_baseline_roles(assignments)
    post_ticket_roles = compute_post_ticket_roles(tickets, access_changes, baseline_roles)
    sod_results = evaluate_sod(tickets, sod_rules, post_ticket_roles)
    summary, top_users = summarize_results(sod_results)
    report_path = REPORTS_DIR / "sod_ticket_summary.md"
    write_markdown_report(summary, top_users, report_path)
    tickets_with_sod_path = DATA_DIR / "tickets_with_sod.csv"
    write_tickets_with_sod(tickets, sod_results, tickets_with_sod_path)
    print(
        f"SoD ticket summary written to {report_path.as_posix()} "
        f"and {tickets_with_sod_path.as_posix()}"
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # pragma: no cover - CLI convenience
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

