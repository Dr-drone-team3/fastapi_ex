from src import function

TEST_TABLE = "test_table"


class TestFunction:
    def test_send_to_db(self) -> None:
        assert function.send_to_db(TEST_TABLE, "테스트")

    def teardown_method(self) -> None:
        assert function.clear_db(TEST_TABLE)
