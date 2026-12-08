import oracledb
from dotenv import dotenv_values


class DB:
    @staticmethod
    def get() -> oracledb.Connection:
        """데이터베이스 연결 객체 반환"""
        config = dotenv_values(".env")
        con = oracledb.connect(
            user=config["DB_USER"],
            password=config["DB_PASSWORD"],
            dsn=config["DB_DSN"],
        )
        return con
