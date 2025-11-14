"""Create SAP access change analytics and markdown report."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Tuple

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
REPORTS_DIR = PROJECT_ROOT / "reports"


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

REQUIRED_ROLE_COLUMNS = {
    "role_id",
    "role_name",
    "module",
    "description",
    "criticality",
}

REQUIRED_USER_COLUMNS = {
    "user_id",
    "full_name",
    "department",
    "status",
    "start_date",
    "end_date",
}


def load_data() -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load access changes, roles, and users dataframes."""
    access_changes_path = DATA_DIR / "access_changes.csv"
    roles_path = DATA_DIR / "roles.csv"
    users_path = DATA_DIR / "users.csv"

    for path in (access_changes_path, roles_path, users_path):
        if not path.exists():
            raise FileNotFoundError(f"Missing required data file: {path}")

    changes = pd.read_csv(access_changes_path, parse_dates=["changed_at"])
    roles = pd.read_csv(roles_path)
    users = pd.read_csv(users_path)

    _validate_columns(changes, REQUIRED_ACCESS_CHANGE_COLUMNS, "access_changes.csv")
    _validate_columns(roles, REQUIRED_ROLE_COLUMNS, "roles.csv")
    _validate_columns(users, REQUIRED_USER_COLUMNS, "users.csv")

    return changes, roles, users


def _validate_columns(df: pd.DataFrame, required: set[str], source_name: str) -> None:
    """Ensure required columns exist."""
    missing = required - set(df.columns)
    if missing:
        raise ValueError(
            f"{source_name} is missing required columns: {', '.join(sorted(missing))}"
        )


def summarize_changes(
    changes: pd.DataFrame, roles: pd.DataFrame, users: pd.DataFrame
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Summarize access change activity."""
    enriched = changes.merge(
        roles[["role_id", "role_name", "criticality"]],
        on="role_id",
        how="left",
        validate="many_to_one",
    ).merge(
        users[["user_id", "department"]],
        on="user_id",
        how="left",
        validate="many_to_one",
    )

    by_role = (
        enriched.groupby(
            ["role_id", "role_name", "criticality", "change_type"], dropna=False
        )
        .agg(change_count=("change_id", "count"))
        .reset_index()
    )

    critical_by_dept = (
        enriched.loc[enriched["criticality"] == "Critical"]
        .groupby(["department"], dropna=False)
        .agg(critical_changes=("change_id", "count"))
        .reset_index()
    )

    return by_role, critical_by_dept


def write_markdown_report(
    by_role: pd.DataFrame, critical_by_dept: pd.DataFrame, output_path: Path
) -> None:
    """Write access change markdown report to disk."""
    lines = ["# SAP Access Change Summary", ""]
    lines.append("## Changes by Role")
    lines.extend(_markdown_table(by_role, ["Role ID", "Role Name", "Criticality", "Change Type", "Count"]))

    lines.append("## Critical Access Changes by Department")
    lines.extend(_markdown_table(critical_by_dept, ["Department", "Critical Changes"]))

    output_path.write_text("\n".join(lines), encoding="utf-8")


def _markdown_table(df: pd.DataFrame, headers: list[str]) -> list[str]:
    """Render a DataFrame as markdown table lines."""
    if df.empty:
        return ["_No data available._", ""]

    df_to_print = df.copy()
    df_to_print.columns = headers
    header = " | ".join(df_to_print.columns)
    separator = " | ".join(["---"] * len(df_to_print.columns))
    rows = [" | ".join(map(str, row)) for row in df_to_print.itertuples(index=False)]
    return [header, separator, *rows, ""]


def ensure_reports_dir() -> None:
    """Ensure reports directory exists."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    """Main entry point for CLI."""
    ensure_reports_dir()
    changes, roles, users = load_data()
    by_role, critical_by_dept = summarize_changes(changes, roles, users)
    output_path = REPORTS_DIR / "access_change_summary.md"
    write_markdown_report(by_role, critical_by_dept, output_path)
    print(f"Access change report written to {output_path.as_posix()}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # pragma: no cover - CLI convenience
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

