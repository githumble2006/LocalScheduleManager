from datetime import datetime
from storage import save_schedules
from storage import load_schedules, save_schedules


def register_schedule(schedules):

    print("\n[일정 등록]")

    # 제목 입력
    title = input("일정 제목: ").strip()

    if not title:
        print("일정 제목은 필수 입력 항목입니다.")
        return

    # 날짜 입력
    date = input("일정 날짜 (YYYY-MM-DD): ").strip()

    try:
        parsed_date = datetime.strptime(date, "%Y-%m-%d")

        if parsed_date.strftime("%Y-%m-%d") != date:
            raise ValueError

    except ValueError:
        print("올바른 날짜를 입력해주세요.")
        return

    # 설명 입력
    description = input("일정 설명 (선택): ").strip()

    # 고유 ID 생성
    if schedules:
        new_id = max(item["id"] for item in schedules) + 1
    else:
        new_id = 1

    # 새로운 일정 생성
    new_schedule = {
        "id": new_id,
        "title": title,
        "date": date,
        "description": description,
        "completed": False
    }

    # 리스트에 일정 추가
    schedules.append(new_schedule)

    # JSON 파일에 저장
    if save_schedules(schedules):
        print(f"\n일정이 등록되었습니다. (ID: {new_id})")
    else:
        schedules.pop()
        print("일정 저장에 실패했습니다.")

def list_schedules(schedules):

    print("\n[일정 목록]")

    if not schedules:
        print("등록된 일정이 없습니다.")
        return

    sorted_schedules = sorted(
        schedules,
        key=lambda item: item["date"]
    )

    for item in sorted_schedules:

        status = "완료" if item["completed"] else "미완료"

        print("--------------------------------")
        print(f"ID: {item['id']}")
        print(f"제목: {item['title']}")
        print(f"날짜: {item['date']}")
        print(f"상태: {status}")

    print("--------------------------------")

def detail_schedule(schedules):

    print("\n[일정 상세 조회]")

    try:
        schedule_id = int(input("조회할 일정 ID: "))
    except ValueError:
        print("ID는 숫자로 입력해주세요.")
        return

    for item in schedules:

        if item["id"] == schedule_id:

            status = "완료" if item["completed"] else "미완료"

            print("--------------------------------")
            print(f"ID: {item['id']}")
            print(f"제목: {item['title']}")
            print(f"날짜: {item['date']}")
            print(f"설명: {item['description']}")
            print(f"완료 여부: {status}")
            print("--------------------------------")

            return

    print("해당 ID의 일정을 찾을 수 없습니다.")

def update_schedule(schedules):

    print("\n[일정 수정]")

    try:
        schedule_id = int(input("수정할 일정 ID: "))
    except ValueError:
        print("ID는 숫자로 입력해주세요.")
        return

    # 수정할 일정 검색
    target = None

    for item in schedules:
        if item["id"] == schedule_id:
            target = item
            break

    if target is None:
        print("해당 ID의 일정을 찾을 수 없습니다.")
        return

    print("수정할 항목을 선택하세요.")
    print("1. 제목")
    print("2. 날짜")
    print("3. 설명")

    field_choice = input("선택: ").strip()

    if field_choice not in ("1", "2", "3"):
        print("잘못된 입력입니다.")
        return

    # 기존 데이터 백업
    old_data = target.copy()

    if field_choice == "1":
        new_title = input("새로운 제목 (Enter: 취소): ").strip()

        if not new_title:
            print("수정을 취소했습니다.")
            return

        target["title"] = new_title

    elif field_choice == "2":
        new_date = input("새로운 날짜 (Enter: 취소): ").strip()

        if not new_date:
            print("수정을 취소했습니다.")
            return

        try:
            parsed_date = datetime.strptime(new_date, "%Y-%m-%d")

            if parsed_date.strftime("%Y-%m-%d") != new_date:
                raise ValueError

        except ValueError:
            print("올바르지 않은 날짜입니다.")
            return

        target["date"] = new_date

    else:
        new_description = input("새로운 설명 (Enter: 취소): ").strip()

        if not new_description:
            print("수정을 취소했습니다.")
            return

        target["description"] = new_description

    # 저장
    if save_schedules(schedules):
        print("일정이 수정되었습니다.")
    else:
        target.update(old_data)
        print("수정 내용을 저장하지 못했습니다.")

def delete_schedule(schedules):

    print("\n[일정 삭제]")

    try:
        schedule_id = int(input("삭제할 일정 ID: "))
    except ValueError:
        print("ID는 숫자로 입력해주세요.")
        return

    # 삭제할 일정 검색
    target = None

    for item in schedules:
        if item["id"] == schedule_id:
            target = item
            break

    if target is None:
        print("해당 ID의 일정을 찾을 수 없습니다.")
        return

    # 삭제 전 확인
    print(f"삭제 대상: {target['title']}")
    confirm = input("정말 삭제하시겠습니까? (y/n): ").strip().lower()

    if confirm != "y":
        print("삭제를 취소했습니다.")
        return

    # 일정 삭제
    schedules.remove(target)

    # JSON 파일 저장
    if save_schedules(schedules):
        print("일정이 삭제되었습니다.")
    else:
        schedules.append(target)
        print("삭제 내용을 저장하지 못했습니다.")

def change_status(schedules):

    print("\n[완료 상태 변경]")

    try:
        schedule_id = int(input("변경할 일정 ID: "))
    except ValueError:
        print("ID는 숫자로 입력해주세요.")
        return

    # 일정 검색
    target = None

    for item in schedules:
        if item["id"] == schedule_id:
            target = item
            break

    if target is None:
        print("해당 ID의 일정을 찾을 수 없습니다.")
        return

    current_status = "완료" if target["completed"] else "미완료"

    print(f"현재 상태: {current_status}")
    print("1. 완료")
    print("2. 미완료")

    choice = input("변경할 상태를 선택하세요: ").strip()

    if choice == "1":
        new_status = True

    elif choice == "2":
        new_status = False

    else:
        print("잘못된 입력입니다.")
        return

    # 기존 상태 백업
    old_status = target["completed"]

    target["completed"] = new_status

    if save_schedules(schedules):
        print("완료 상태가 변경되었습니다.")
    else:
        target["completed"] = old_status
        print("상태 저장에 실패했습니다.")