🩺 Health Record Manager

간단한 콘솔 기반의 건강 관리 프로그램으로, MySQL DB를 사용해 개인의 키, 몸무게, BMI, 메모 등을 기록/조회/수정/삭제할 수 있습니다.


📋 주요 기능

| 기능           | 설명                                 |
| ------------ | ---------------------------------- |
| ✅ 건강 기록 추가   | 키, 몸무게, 메모를 입력받아 DB에 저장            |
| 📖 건강 기록 조회  | 저장된 기록을 최신순으로 조회 및 BMI 자동 계산       |
| ✏️ 건강 기록 수정  | 선택한 항목(height, weight, memo) 수정 가능 |
| 🗑️ 건강 기록 삭제 | 특정 ID의 기록을 삭제                      |
| 💾 MySQL 연동  | pymysql을 이용해 DB 연결 및 트랜잭션 처리       |


⚙️ 프로젝트 구조

health_record_manager/
│
├── health_manager.py       # 메인 실행 파일 (전체 로직 포함)
├── requirements.txt        # 필요한 라이브러리 목록
└── README.md               # 설명 파일


🧩 사용된 기술

Python 3.8
MySQL 8.0
pymysql (DB 연결 라이브러리)


💽 데이터베이스 설정

1. MySQL에서 데이터베이스 생성:

   sql
   CREATE DATABASE health_db;
   USE health_db;

2. 테이블 생성:
    sql
   CREATE TABLE health_records (
       id INT AUTO_INCREMENT PRIMARY KEY,
       height FLOAT NOT NULL,
       weight FLOAT NOT NULL,
       memo VARCHAR(255),
       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );

3. (선택) 포트 확인 및 설정
   MySQL 기본 포트는 `3306`이지만, 코드에서는 `3307`로 되어 있습니다.
   실제 환경에 맞게 `get_db_connection()` 함수의 `port`를 수정하세요.


🚀 실행 방법

1. 의존성 설치

   bash
   pip install pymysql

2. 프로그램 실행

   bash
   python health_manager.py
   
3. 콘솔 메뉴 예시

   === 건강 관리 프로그램 ===
   1. 건강 기록 추가
   2. 건강 기록 조회
   3. 건강 기록 수정
   4. 건강 기록 삭제
   5. 종료
   선택:

📊 예시 출력

=== 건강 기록 목록 ===
ID: 3, 키: 170.0 cm, 몸무게: 65.0 kg, bmi: 22.49 메모: 운동 시작, 작성일: 2025-11-06 10:30:12
ID: 2, 키: 168.5 cm, 몸무게: 70.0 kg, bmi: 24.67 메모: 식단 조절 중, 작성일: 2025-11-05 21:14:03

🧠 코드 설명

get_db_connection()
  → DB 연결 설정. 실패 시 프로그램 종료.
add_record()
  → 사용자 입력을 받아 INSERT 실행.
get_records()
  → SELECT로 데이터 조회, BMI 계산 포함.
update_record()
  → 특정 필드만 선택적으로 수정 가능.
delete_record()
  → ID 기반 삭제 처리.
main()
  → 메뉴 기반 루프, commit/rollback 관리.


⚠️ 주의사항
* `update_record()`에서 `update_field` 입력 시 SQL 인젝션 방지를 위해
  `height`, `weight`, `memo` 이외의 값은 수정되지 않도록 검증을 추가하는 것이 좋습니다.

python
  if update_field not in ("height", "weight", "memo"):
      print("잘못된 필드명입니다.")
      return


💡 향후 개선 아이디어

* BMI 자동 계산 컬럼 추가 (DB 트리거 또는 앱 내부 계산)
* 날짜별 체중 변화 그래프 시각화 (matplotlib)
* Streamlit 기반 GUI 버전

🧾 라이선스

MIT License © 2025 [ygrace3442]
