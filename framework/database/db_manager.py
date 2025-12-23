from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from typing import List, Dict, Any
from framework.utilities.logger import log

class DBManager:
    """
    Database Utility using SQLAlchemy.
    Supports raw SQL execution, transaction management, and stored procedures.
    """

    def __init__(self, connection_string: str):
        self.engine = create_engine(connection_string)
        self.Session = sessionmaker(bind=self.engine)
        log.info("DB Connection initialized.")

    def execute_query(self, query: str, params: Dict = None) -> List[Dict[str, Any]]:
        """Execute a SELECT query and return list of dicts."""
        log.info(f"Executing SQL: {query}")
        with self.engine.connect() as conn:
            result = conn.execute(text(query), params or {})
            if result.returns_rows:
                return [dict(row._mapping) for row in result]
            return []

    def execute_non_query(self, query: str, params: Dict = None):
        """Execute INSERT/UPDATE/DELETE."""
        log.info(f"Executing SQL (Non-Query): {query}")
        with self.engine.begin() as conn:  # Auto-commit
            conn.execute(text(query), params or {})

    def execute_transaction(self, queries: List[str]):
        """Execute multiple queries in a single atomic transaction."""
        log.info("Executing Transaction Block")
        with self.engine.begin() as conn:
            for q in queries:
                conn.execute(text(q))

    def call_stored_procedure(self, proc_name: str, params: List[Any]):
        """Call a stored procedure (Syntax varies by DB, supporting Postgres/Oracle style)."""
        log.info(f"Calling Procedure: {proc_name} with {params}")
        with self.engine.connect() as conn:
            conn.execute(text(f"CALL {proc_name}(:params)"), {"params": params})

    def bulk_insert(self, table: str, data: List[Dict]):
        """Insert list of dicts into table."""
        if not data:
            return
        log.info(f"Bulk inserting {len(data)} rows into {table}")
        with self.engine.begin() as conn:
            conn.execute(
                text(f"INSERT INTO {table} VALUES ..."), # Simplify for example
                data
            )
