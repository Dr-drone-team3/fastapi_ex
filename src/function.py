import oracledb

from .db import DB


def send_to_db(table: str, text: str) -> bool:
    """DB에 text 추가"""
    try:
        with DB.get() as con, con.cursor() as cursor:
            sql = f"""
                INSERT INTO
                    {table} (comments)
                VALUES
                    (:text)
            """
            cursor.execute(sql, {"text": text})
            con.commit()
            return True

    except oracledb.DatabaseError as e:
        print(f"DB 에러\n {e}")

    return False


def get_from_db(table: str) -> list[tuple[int, str]]:
    try:
        with DB.get() as con, con.cursor() as cursor:
            sql = f"""
                SELECT
                    *
                FROM
                    {table}
                ;
            """
            cursor.execute(sql)
            return cursor.fetchall()

    except oracledb.DatabaseError as e:
        print(f"DB 에러\n {e}")

    return []


def clear_db(table: str) -> bool:
    """지정한 테이블 데이터 모두 삭제"""
    try:
        with DB.get() as con, con.cursor() as cursor:
            sql = f"""
                DELETE FROM {table}
            """
            cursor.execute(sql)
            con.commit()
            return True

    except oracledb.DatabaseError as e:
        print(f"DB 에러\n {e}")

    return False
