"""Generate SAP security ticket metrics and markdown summary report."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Tuple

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


def load_tickets() -> pd.DataFrame:
    """Load and validate ticket data."""
    tickets_path = DATA_DIR / "tickets.csv"
    if not tickets_path.exists():
        raise FileNotFoundError(f"Missing required data file: {tickets_path}")

    tickets = pd.read_csv(
        tickets_path,
        parse_dates=["created_at", "resolved_at"],
    )

    missing_cols = REQUIRED_TICKET_COLUMNS - set(tickets.columns)
    if missing_cols:
        raise ValueError(
            f"tickets.csv is missing required columns: {', '.join(sorted(missing_cols))}"
        )

    tickets["resolution_hours"] = (
        (tickets["resolved_at"] - tickets["created_at"])
        .dt.total_seconds()
        .div(3600)
    )

    return tickets


def _percentage(series: pd.Series, expected_value: str) -> float:
    """Return percentage of entries equal to expected_value."""
    if series.empty:
        return 0.0
    return (
        (series == expected_value).sum() / len(series) * 100
    )


def _format_group_metrics(df: pd.DataFrame, group_columns: list[str]) -> pd.DataFrame:
    """Compute grouped metrics for tickets."""
    grouped = df.groupby(group_columns, dropna=False)
    metrics = grouped.agg(
        ticket_count=("ticket_id", "count"),
        avg_resolution_hours=("resolution_hours", "mean"),
        sla_compliance_pct=("sla_breached", lambda s: _percentage(s, "No")),
        reopen_rate_pct=("reopened", lambda s: _percentage(s, "Yes")),
    ).reset_index()
    metrics["avg_resolution_hours"] = metrics["avg_resolution_hours"].round(2)
    metrics["sla_compliance_pct"] = metrics["sla_compliance_pct"].round(1)
    metrics["reopen_rate_pct"] = metrics["reopen_rate_pct"].round(1)
    return metrics


def summarize_tickets(tickets: pd.DataFrame) -> Tuple[dict, pd.DataFrame, pd.DataFrame]:
    """Summarize ticket metrics overall, by request type, and by priority."""
    resolved = tickets.dropna(subset=["resolved_at"]).copy()
    overall = {
        "total_tickets": int(tickets["ticket_id"].nunique()),
        "avg_resolution_hours": float(
            round(resolved["resolution_hours"].mean(), 2) if not resolved.empty else 0.0
        ),
        "sla_compliance_pct": float(round(_percentage(tickets["sla_breached"], "No"), 1)),
        "reopen_rate_pct": float(round(_percentage(tickets["reopened"], "Yes"), 1)),
    }

    by_type = _format_group_metrics(
        tickets, ["request_type"]
    )
    by_priority = _format_group_metrics(
        tickets, ["priority"]
    )
    return overall, by_type, by_priority


def write_markdown_report(
    overall: dict,
    by_type: pd.DataFrame,
    by_priority: pd.DataFrame,
    output_path: Path,
) -> None:
    """Write ticket metrics markdown report."""
    lines = ["# SAP Security Ticket Metrics", ""]
    lines.append("## Overall")
    lines.extend(
        [
            f"- Total tickets: {overall['total_tickets']}",
            f"- Average resolution time (hours): {overall['avg_resolution_hours']}",
            f"- SLA compliance (%): {overall['sla_compliance_pct']}",
            f"- Reopen rate (%): {overall['reopen_rate_pct']}",
            "",
        ]
    )

    def _markdown_table(df: pd.DataFrame) -> list[str]:
        if df.empty:
            return ["_No data available._", ""]

        df_to_print = df.copy()
        df_to_print.columns = [col.replace("_", " ").title() for col in df_to_print.columns]
        header = " | ".join(df_to_print.columns)
        separator = " | ".join(["---"] * len(df_to_print.columns))
        rows = [" | ".join(map(str, row)) for row in df_to_print.itertuples(index=False)]
        return [header, separator, *rows, ""]

    lines.append("## By Request Type")
    lines.extend(_markdown_table(by_type))

    lines.append("## By Priority")
    lines.extend(_markdown_table(by_priority))

    output_path.write_text("\n".join(lines), encoding="utf-8")


def ensure_reports_dir() -> None:
    """Ensure the reports directory exists."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    """Run ticket metrics processing pipeline."""
    ensure_reports_dir()
    tickets = load_tickets()
    overall, by_type, by_priority = summarize_tickets(tickets)
    output_path = REPORTS_DIR / "ticket_metrics_summary.md"
    write_markdown_report(overall, by_type, by_priority, output_path)
    print(f"Ticket metrics report written to {output_path.as_posix()}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # pragma: no cover - CLI convenience
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

