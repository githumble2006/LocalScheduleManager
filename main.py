from storage import load_schedules
from schedule import (
    register_schedule,
    list_schedules,
    detail_schedule,
    update_schedule,
    delete_schedule,
    change_status
)


def show_menu():
    print("\n================================")
    print("     LOCAL SCHEDULE MANAGER")
    print("================================")
    print("1. 일정 등록")
    print("2. 일정 목록 조회")
    print("3. 일정 상세 조회")
    print("4. 일정 수정")
    print("5. 일정 삭제")
    print("6. 완료 상태 변경")
    print("0. 프로그램 종료")
    print("================================")


def main():

    schedules = load_schedules()

    while True:

        show_menu()

        choice = input("메뉴를 선택하세요: ").strip()

        if choice == "1":
            register_schedule(schedules)

        elif choice == "2":
            list_schedules(schedules)

        elif choice == "3":
            detail_schedule(schedules)

        elif choice == "4":
            update_schedule(schedules)

        elif choice == "5":
            delete_schedule(schedules)

        elif choice == "6":
            change_status(schedules)

        elif choice == "0":
            print("프로그램을 종료합니다.")
            break

        else:
            print("잘못된 입력입니다. 다시 선택해주세요.")


if __name__ == "__main__":
    main()