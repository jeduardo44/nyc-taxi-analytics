"""Load the daily_trips model for one day into DuckDB."""
from datetime import date, timedelta
from pathlib import Path

import duckdb

SQL = Path(__file__).parent.parent / "models" / "daily_trips.sql"


def run(con: duckdb.DuckDBPyConnection, day: date) -> None:
    """Replace the rows of `day` in daily_trips."""
    start, end = day, day + timedelta(days=1)
    con.execute("delete from daily_trips where pickup_date = ?", [day])
    con.execute(f"insert into daily_trips {SQL.read_text()}", [start, end])
