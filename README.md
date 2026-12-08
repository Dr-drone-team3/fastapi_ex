# fastapi_ex
Example Project using FastAPI

- Terminal
```
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -e .

```

- Starting Server
```
fastapi dev src/main.py
```


- Creating SQL User
```sql
CREATE user scott IDENTIFIED BY 1234 account unlock
;


GRANT CONNECT,
RESOURCE,
UNLIMITED TABLESPACE TO scott
;


GRANT
CREATE TABLE,
CREATE VIEW,
CREATE SEQUENCE,
CREATE SYNONYM,
CREATE PROCEDURE,
CREATE trigger,
CREATE MATERIALIZED VIEW TO scott,
CREATE session TO scott
;
```

- Creating Table
```sql
DROP INDEX pk_real_table
;


/* 실제 테이블 */
DROP TABLE real_table CASCADE constraints
;


/* 실제 테이블 */
CREATE TABLE real_table (
    id NUMBER(8) generated always AS identity (
        START WITH 1 increment BY 1 cache 20
    ),
    /* 번호 */
    comments nvarchar2 (8) NOT NULL /* 이름 */
)
;


COMMENT ON TABLE real_table IS '실제 테이블'
;


COMMENT ON column real_table.id IS '번호'
;


COMMENT ON column real_table.comments IS '이름'
;


CREATE UNIQUE INDEX pk_real_table ON real_table (id ASC)
;


ALTER TABLE real_table
ADD constraint pk_real_table primary key (id)
;


DROP INDEX pk_test_table
;


/* 테스트 테이블 */
DROP TABLE test_table CASCADE constraints
;


/* 테스트 테이블 */
CREATE TABLE test_table (
    id NUMBER(8) generated always AS identity (
        START WITH 1 increment BY 1 cache 20
    ),
    /* 번호 */
    comments nvarchar2 (8) NOT NULL /* 이름 */
)
;


COMMENT ON TABLE test_table IS '테스트 테이블'
;


COMMENT ON column test_table.id IS '번호'
;


COMMENT ON column test_table.comments IS '이름'
;


CREATE UNIQUE INDEX pk_test_table ON test_table (id ASC)
;


ALTER TABLE test_table
ADD constraint pk_test_table primary key (id)
;
```