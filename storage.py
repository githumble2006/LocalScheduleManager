import json
from pathlib import Path

# 데이터 파일 위치
DATA_FILE = Path(__file__).parent / "schedules.json"


# 일정 데이터 불러오기
def load_schedules():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("데이터 파일의 형식이 올바르지 않습니다.")
        return []

    except OSError as error:
        print(f"파일 읽기 오류: {error}")
        return []
    

# 일정 데이터 저장하기
def save_schedules(schedules):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(schedules, file, ensure_ascii=False, indent=4)

        return True

    except OSError as error:
        print(f"파일 저장 오류: {error}")
        return False