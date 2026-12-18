# 일정 관리 프로그램 (Schedule Manager)

## 1. 프로젝트 소개

Python을 이용하여 구현한 일정 관리 프로그램입니다.

사용자가 일정을 등록하고 조회, 수정, 삭제할 수 있으며, 완료 여부를 관리할 수 있습니다.

JSON 파일을 활용하여 프로그램 종료 후에도 데이터가 유지되도록 구현했습니다.

## 2. 개발 환경

- Language: Python
- IDE: Visual Studio Code
- Data Storage: JSON

## 3. 주요 기능

- 일정 등록
- 전체 일정 조회
- 일정 상세 조회
- 일정 수정
- 일정 삭제
- 일정 완료 상태 변경
- JSON 파일을 이용한 데이터 저장 및 불러오기
- 잘못된 입력 및 존재하지 않는 일정에 대한 예외 처리

## 4. 프로젝트 구조

```text
Schedule-Manager/
├── main.py
├── schedule.py
├── storage.py
├── schedules.json
└── README.md
```

## 5. 실행 방법

1. 프로젝트 폴더를 다운로드합니다.
2. 터미널에서 프로젝트 폴더로 이동합니다.
3. 다음 명령어를 실행합니다.

```bash
python main.py
```

## 6. 데이터 저장

일정 데이터는 `schedules.json` 파일에 저장됩니다.

프로그램을 종료하고 다시 실행해도 기존 일정 데이터를 불러올 수 있습니다.