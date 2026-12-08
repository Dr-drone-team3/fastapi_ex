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