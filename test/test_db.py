import oracledb
import pytest

from src.db import DB


class TestDB:
    def test_connection(self):
        try:
            with DB.get() as con, con.cursor() as cursor:
                assert isinstance(con, oracledb.Connection)
                assert isinstance(cursor, oracledb.Cursor)

        except oracledb.DatabaseError as e:
            pytest.fail(f"[DB 에러]\n{e}")
