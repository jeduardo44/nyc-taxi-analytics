"""Load the tips_by_payment model for one day into DuckDB."""
from datetime import date, timedelta
from pathlib import Path

import duckdb

SQL = Path(__file__).parent.parent / "models" / "tips_by_payment.sql"


def run(con: duckdb.DuckDBPyConnection, day: date) -> None:
    """Replace the rows of `day` in tips_by_payment."""
    start, end = day, day + timedelta(days=1)
    con.execute("delete from tips_by_payment")
    con.execute(f"insert into tips_by_payment {SQL.read_text()}", [start, end])
