import pymysql
from pymysql.cursors import Cursor

# db 연결하는 함수
def get_db_connection() -> pymysql.Connection:
    try:
        return pymysql.connect(
            host="localhost",
            port=3307,
            user="root",
            password='1234',
            database='health_db'
        )
    except Exception as e:
        print(f"데이터베이스 연결 실패: {e}")
        exit(1)

def add_record(cursor: Cursor):
    """건강 기록 추가"""
    
    try:
        height = float(input("키(cm): "))
        weight = float(input("몸무게(kg): "))
        memo = input("메모: ")

        sql = """INSERT INTO health_records (height, weight, memo) VALUES (%s, %s, %s)"""
        cursor.execute(sql, (height, weight, memo))
        print("건강 기록이 추가되었습니다.")

    except Exception as e:
        print(f"건강 기록 추가 중 오류 발생: {e}")  

def get_records(cursor: Cursor):
    sql = "SELECT id, height, weight, memo, created_at FROM health_records ORDER BY created_at DESC"
    cursor.execute(sql)
    records = cursor.fetchall()

    if not records:
        print("저장된 건강 기록이 없습니다.")
        return
    
    print("\n=== 건강 기록 목록 ===")
    for record in records:
        id, height, weight, memo, created_at = record
        print(f"ID: {id}, 키: {height} cm, 몸무게: {weight} kg, bmi: {(weight/(height/100)**2):.2f} 메모: {memo}, 작성일: {created_at}")



def update_record(cursor: Cursor):
    record_id = input("수정할 기록 ID: ")
    update_field = input("수정할 필드 (height, weight, memo): ")
    new_value = input("새로운 값: ")

    sql = f"UPDATE health_records SET {update_field} = %s WHERE id = %s"
    cursor.execute(sql, (new_value, record_id))
    print("건강 기록이 수정되었습니다.")

def delete_record(cursor: Cursor):
    record_id = input("삭제할 기록 ID: ")
    sql = "DELETE FROM health_records WHERE id = %s"
    cursor.execute(sql, (record_id,))
    print("건강 기록이 삭제되었습니다.")


def show_menu() -> str:
    """메뉴 표시"""
    print("\n=== 건강 관리 프로그램 ===")
    print("1. 건강 기록 추가")
    print("2. 건강 기록 조회")
    print("3. 건강 기록 수정")
    print("4. 건강 기록 삭제")
    print("5. 종료")
    return get_user_choice()

def get_user_choice() -> str:
    """사용자 선택 입력"""
    return input("\n선택: ")

def main():
    """메인 함수"""
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        while True:
            choice = show_menu()

            if choice == "1":
                add_record(cursor)
                conn.commit()
            elif choice == "2":
                get_records(cursor)
            elif choice == "3":
                update_record(cursor)
                conn.commit()
            elif choice == "4":
                delete_record(cursor)
                conn.commit()
            elif choice == "5":
                print("프로그램을 종료합니다.")
                break
            else:
                print("올바른 메뉴를 선택해주세요.")

    except Exception as e:
        print(f"프로그램 실행 중 오류 발생: {e}")
        conn.rollback()

    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    main()
