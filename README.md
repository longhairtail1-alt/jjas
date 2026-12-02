# 전주대학교 사이버캠퍼스 과제 확인 프로그램

전주대학교 사이버캠퍼스(`https://cyber.jj.ac.kr`)에 로그인하여 수강
강의의 과제 목록과 제출 상태를 확인하고, 마감이 가까운 과제를 우선적으로
관리할 수 있는 **Streamlit 기반 과제 확인 프로그램**입니다.

사이버캠퍼스에서 가져온 과제뿐 아니라 사용자가 직접 과제를 추가할 수도
있습니다. 과제는 마감일이 빠른 순서로 정렬되며, 강의·긴급도·제출 상태를
기준으로 필요한 항목만 골라 볼 수 있습니다.

------------------------------------------------------------------------

## 1. 주요 기능

  -----------------------------------------------------------------------
  기능                                설명
  ----------------------------------- -----------------------------------
  사이버캠퍼스 로그인                 학번과 비밀번호를 입력해 Moodle
                                      웹서비스 토큰을 발급받습니다.

  과제 목록 조회                      로그인한 계정의 강의와 각 강의에
                                      등록된 과제 정보를 가져옵니다.

  제출 상태 확인                      각 과제의 제출 상태를 조회해 제출,
                                      미제출, 확인불가로 표시합니다.

  마감 임박 표시                      남은 시간에 따라 과제의 긴급도를
                                      구분합니다.

  마감 지난 과제 제외                 현재 시각보다 마감 시각이 이전인
                                      과제는 목록에서 제외합니다.

  남은 시간 계산                      마감까지 남은 일·시간·분을
                                      표시합니다.

  과제 직접 추가                      사이버캠퍼스에 등록되지 않은 과제도
                                      직접 등록할 수 있습니다.

  직접 추가 과제 관리                 직접 등록한 과제를 완료 처리하거나
                                      삭제할 수 있습니다.

  검색 조건 설정                      강의, 긴급도, 미제출 여부를
                                      기준으로 목록을 필터링합니다.

  조회 결과 캐싱                      동일한 API 조회의 반복을 줄이기
                                      위해 일정 시간 결과를 캐시합니다.

  병렬 상태 조회                      여러 과제의 제출 상태를 스레드 풀로
                                      동시에 조회합니다.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 2. 실행 환경 및 사용 기술

-   Python 3.10 이상 권장
-   Streamlit
-   Pandas
-   Requests
-   Python 표준 라이브러리: `json`, `uuid`, `datetime`, `pathlib`,
    `zoneinfo`, `concurrent.futures`

### 사용 라이브러리의 역할

  -----------------------------------------------------------------------
  라이브러리                          사용 목적
  ----------------------------------- -----------------------------------
  `streamlit`                         로그인 화면, 입력 폼, 버튼, 과제 표
                                      등 웹 화면 구성

  `pandas`                            과제 정보를 DataFrame으로 정리하고
                                      정렬·필터링

  `requests`                          사이버캠퍼스 로그인 및 API 통신

  `json`                              직접 추가한 과제 정보를 JSON 파일로
                                      저장·불러오기

  `uuid`                              직접 추가한 과제마다 고유 ID 생성

  `ThreadPoolExecutor`                여러 과제의 제출 상태를 병렬로 조회

  `datetime`, `date`, `time`          현재 시각, 마감 날짜·시간, 남은
                                      시간 계산

  `ZoneInfo`                          한국 표준시(`Asia/Seoul`) 적용

  `Path`                              프로그램 파일과 같은 폴더의 JSON
                                      파일 경로 관리
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 3. 프로젝트 파일 구성

``` text
project/
│
├── assignment_dashboard.py   # 프로그램의 전체 코드
├── requirements.txt          # 필요한 Python 라이브러리 목록
└── my_assignments.json        # 직접 추가한 과제 정보(실행 중 자동 생성)
```

### 파일 설명

-   **`assignment_dashboard.py`**: 로그인, API 통신, 과제 정보 처리,
    화면 출력 등 프로그램의 핵심 기능이 들어 있습니다.
-   **`requirements.txt`**: 프로그램 실행에 필요한 외부 라이브러리를
    기록합니다.
-   **`my_assignments.json`**: 사용자가 직접 추가한 과제의 이름, 강의,
    마감일, 링크, 메모, 완료 여부 등을 저장합니다. 파일이 없으면
    프로그램이 빈 목록으로 시작하고, 과제를 저장할 때 생성됩니다.

------------------------------------------------------------------------

## 4. 설치 및 실행 방법

### 4-1. Python 설치 확인

터미널 또는 명령 프롬프트에서 다음 명령어를 실행합니다.

``` bash
python --version
```

Python 버전이 출력되는지 확인합니다.

### 4-2. 프로젝트 폴더로 이동

`assignment_dashboard.py`와 `requirements.txt`가 들어 있는 폴더에서 명령
프롬프트를 실행합니다.

### 4-3. 라이브러리 설치

``` bash
pip install -r requirements.txt
```

현재 `requirements.txt`에는 다음 항목이 기록되어 있습니다.

``` text
streamlit>=1.30
pandas
requests
gspread
google-auth
```

이 프로그램 코드에서 직접 사용하는 핵심 외부 라이브러리는 `streamlit`,
`pandas`, `requests`입니다. `gspread`와 `google-auth`도 요구사항 파일에
포함되어 있지만, 제공된 `assignment_dashboard.py`에서는 직접 호출하지
않습니다.

### 4-4. 프로그램 실행

``` bash
streamlit run assignment_dashboard.py
```

명령 실행 후 터미널에 표시되는 로컬 주소를 웹 브라우저에서 엽니다.
일반적으로 다음과 같은 주소가 사용됩니다.

``` text
http://localhost:8501
```

프로그램을 종료하려면 실행 중인 터미널에서 `Ctrl + C`를 누릅니다.

------------------------------------------------------------------------

## 5. 프로그램 전체 동작 순서

``` text
프로그램 실행
    ↓
Streamlit 화면 설정 및 로그인 상태 확인
    ↓
학번과 비밀번호 입력
    ↓
사이버캠퍼스에 로그인 요청
    ↓
웹서비스 토큰 발급
    ↓
토큰을 이용해 강의·과제 목록 요청
    ↓
직접 추가한 과제 JSON 파일 읽기
    ↓
마감이 지나지 않은 과제 선별
    ↓
각 과제의 제출 상태 병렬 조회
    ↓
과제별 남은 시간과 긴급도 계산
    ↓
마감일이 빠른 순서로 정렬
    ↓
요약 수치와 필터가 적용된 과제 목록 출력
```

프로그램은 크게 **로그인 및 API 통신**, **데이터 저장 및 가공**, **화면
구성 및 사용자 조작** 단계로 나눌 수 있습니다.

------------------------------------------------------------------------

# 6. 코드 상세 설명

## 6-1. 라이브러리 불러오기

``` python
import json
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, date, time
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import requests
import streamlit as st
```

프로그램에서 사용할 기능을 제공하는 라이브러리를 불러옵니다.

-   `json`: 직접 추가한 과제 정보를 JSON 형식으로 읽고 저장합니다.
-   `uuid`: 직접 추가한 과제에 중복되지 않는 고유 ID를 부여합니다.
-   `ThreadPoolExecutor`: 여러 과제의 제출 상태를 동시에 요청합니다.
-   `datetime`, `date`, `time`: 현재 시각과 과제 마감 날짜·시간을
    처리합니다.
-   `Path`: JSON 파일의 위치를 관리합니다.
-   `ZoneInfo`: 한국 시간대를 지정합니다.
-   `pandas`: 과제 정보를 표 형태로 처리합니다.
-   `requests`: 사이버캠퍼스 서버에 HTTP 요청을 보냅니다.
-   `streamlit`: 브라우저에서 사용할 프로그램 화면을 구성합니다.

## 6-2. 기본 설정 및 상수

``` python
BASE_URL = "https://cyber.jj.ac.kr"
TOKEN_URL = f"{BASE_URL}/login/token.php"
API_URL = f"{BASE_URL}/webservice/rest/server.php"
KST = ZoneInfo("Asia/Seoul")
MANUAL_FILE = Path(__file__).with_name("my_assignments.json")

SUBMITTED, PENDING, UNKNOWN = "✅ 제출", "❌ 미제출", "❔ 확인불가"
URGENCY_LEVELS = [(0, "⚫ 마감"), (24, "🔴 24시간 이내"),
                  (72, "🟠 3일 이내"), (168, "🟡 7일 이내")]
MAX_WORKERS = 8

SESSION = requests.Session()
```

### 서버 주소 설정

-   `BASE_URL`: 전주대학교 사이버캠퍼스의 기본 주소입니다.
-   `TOKEN_URL`: 학번과 비밀번호를 전달해 로그인 토큰을 발급받는
    주소입니다.
-   `API_URL`: 발급받은 토큰으로 강의 및 과제 정보를 요청하는
    주소입니다.

주소를 변수로 분리했기 때문에 서버 주소가 변경될 경우 관련 설정을
한곳에서 수정할 수 있습니다.

### 시간대 설정

`KST`는 `Asia/Seoul` 시간대를 의미합니다. 서버에서 전달받은 마감 시각과
현재 시각을 한국 시간 기준으로 비교하기 위해 사용합니다.

### 직접 추가 과제 파일 경로

`Path(__file__).with_name("my_assignments.json")`은 현재 Python 파일이
위치한 폴더에서 `my_assignments.json` 파일을 찾도록 합니다. 실행 위치가
달라져도 프로그램 파일과 같은 폴더를 기준으로 저장할 수 있습니다.

### 제출 상태 상수

-   `SUBMITTED`: 제출 완료
-   `PENDING`: 미제출
-   `UNKNOWN`: 제출 상태 확인 불가

문자열을 여러 곳에서 직접 입력하지 않고 상수로 관리해 표시 내용을
일관되게 유지합니다.

### 긴급도 기준

  남은 시간      표시
  -------------- ----------------
  0시간 이하     ⚫ 마감
  24시간 이하    🔴 24시간 이내
  72시간 이하    🟠 3일 이내
  168시간 이하   🟡 7일 이내
  168시간 초과   🟢 여유

실제 목록에서는 이미 마감된 과제를 먼저 제외하므로, 남은 과제에는
일반적으로 24시간 이내부터 7일 이내 또는 여유 상태가 표시됩니다.

### 요청 세션과 병렬 처리 수

-   `MAX_WORKERS = 8`: 제출 상태를 조회할 때 최대 8개의 작업자를
    사용합니다.
-   `requests.Session()`: HTTP 연결을 재사용하기 위한 세션 객체입니다.
    로그인과 API 요청에서 공통으로 사용합니다.

------------------------------------------------------------------------

## 6-3. 직접 추가한 과제 불러오기: `load_manual()`

``` python
def load_manual() -> list:
    try:
        return json.loads(MANUAL_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []
```

사용자가 직접 등록한 과제를 JSON 파일에서 읽어오는 함수입니다.

1.  `MANUAL_FILE.read_text(encoding="utf-8")`로 JSON 파일의 내용을
    읽습니다.
2.  `json.loads()`로 JSON 문자열을 Python 자료형으로 변환합니다.
3.  파일이 존재하지 않거나 JSON 형식이 잘못된 경우 빈 리스트 `[]`를
    반환합니다.

빈 리스트를 반환하므로 처음 실행했을 때 JSON 파일이 아직 없어도
프로그램이 바로 종료되지 않습니다.

## 6-4. 직접 추가한 과제 저장하기: `save_manual()`

``` python
def save_manual(items: list) -> None:
    MANUAL_FILE.write_text(
        json.dumps(items, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
```

과제 목록을 JSON 파일로 저장합니다.

-   `json.dumps(items)`: Python 리스트와 딕셔너리를 JSON 문자열로
    변환합니다.
-   `ensure_ascii=False`: 한글을 유니코드 이스케이프 문자열로 바꾸지
    않고 그대로 저장합니다.
-   `indent=2`: JSON 파일을 들여쓰기해 사람이 읽기 쉽게 만듭니다.
-   `write_text()`: 변환한 내용을 파일에 기록합니다.

`load_manual()`과 `save_manual()`을 함께 사용해 프로그램을 종료한 뒤
다시 실행해도 직접 추가한 과제 정보가 유지되도록 합니다.

------------------------------------------------------------------------

## 6-5. 사이버캠퍼스 로그인: `login()`

``` python
def login(username: str, password: str) -> str:
    r = SESSION.post(TOKEN_URL, timeout=20, data={
        "username": username,
        "password": password,
        "service": "moodle_mobile_app"
    })
    r.raise_for_status()
    result = r.json()

    if "token" not in result:
        raise RuntimeError(result.get("error", "토큰 발급 실패"))

    return result["token"]
```

사용자가 입력한 학번과 비밀번호로 사이버캠퍼스에 로그인하고 API 호출에
사용할 토큰을 발급받는 함수입니다.

### 동작 과정

1.  `SESSION.post()`로 토큰 발급 주소에 POST 요청을 보냅니다.
2.  `username`에 학번, `password`에 비밀번호를 전달합니다.
3.  `service`에는 `moodle_mobile_app`을 전달합니다. 이 값은 Moodle
    모바일 앱 서비스용 토큰을 요청하는 설정입니다.
4.  `timeout=20`은 요청이 지나치게 오래 대기하지 않도록 제한 시간을
    설정합니다.
5.  `raise_for_status()`는 HTTP 오류 응답이 발생했을 때 예외를
    일으킵니다.
6.  `r.json()`으로 서버 응답을 Python 딕셔너리로 변환합니다.
7.  응답에 `token`이 있으면 해당 값을 반환합니다.
8.  토큰이 없으면 서버의 오류 메시지를 사용해 예외를 발생시킵니다.

이 함수가 반환한 토큰은 이후 강의 및 과제 API 요청에 사용됩니다.

## 6-6. 공통 API 요청: `call_api()`

``` python
def call_api(token: str, wsfunction: str, **params):
    r = SESSION.post(API_URL, timeout=30, data={
        "wstoken": token,
        "wsfunction": wsfunction,
        "moodlewsrestformat": "json",
        **params
    })
    r.raise_for_status()
    result = r.json()

    if isinstance(result, dict) and "exception" in result:
        raise RuntimeError(result.get("message", "API 오류"))

    return result
```

로그인 이후 사이버캠퍼스의 여러 API 기능을 호출하는 공통 함수입니다.

### 전달되는 주요 값

  매개변수       역할
  -------------- ------------------------------------
  `token`        로그인 과정에서 발급받은 인증 토큰
  `wsfunction`   실행할 Moodle 웹서비스 기능 이름
  `**params`     API 기능에 추가로 전달할 매개변수

요청 데이터에 포함되는 `wstoken`은 인증 토큰이고, `wsfunction`은 서버에
요청할 기능을 지정합니다. `moodlewsrestformat`은 응답 형식을 JSON으로
지정합니다.

`**params`는 함수 호출 시 전달한 추가 매개변수를 딕셔너리 형태로 받아
요청 데이터에 합칩니다.

예를 들어 다음과 같이 호출할 수 있습니다.

``` python
call_api(token, "mod_assign_get_submission_status", assignid=123)
```

이 경우 `assignid=123`이 추가 요청 데이터에 포함됩니다.

응답이 HTTP 오류이거나 Moodle API 오류 형식으로 반환되면 예외를
발생시킵니다. 정상 응답은 Python 자료형으로 반환합니다.

## 6-7. 강의 및 과제 목록 조회: `get_assignments()`

``` python
@st.cache_data(ttl=300, show_spinner=False)
def get_assignments(token: str) -> list:
    result = call_api(token, "mod_assign_get_assignments")

    if not isinstance(result, dict):
        raise RuntimeError(f"예상하지 못한 응답: {result}")

    return result.get("courses", [])
```

로그인한 사용자의 강의 및 강의별 과제 목록을 가져옵니다.

-   `mod_assign_get_assignments`: Moodle의 과제 목록 조회 기능입니다.
-   `result.get("courses", [])`: 응답에서 강의 목록을 꺼냅니다.
    `courses`가 없으면 빈 리스트를 반환합니다.
-   응답이 딕셔너리가 아니라면 예상하지 못한 응답으로 판단해 오류를
    발생시킵니다.

### 캐싱

`@st.cache_data(ttl=300)`은 함수의 결과를 300초, 즉 5분 동안 캐싱합니다.

같은 입력값으로 함수를 다시 호출할 때 캐시가 유효하면 서버에 다시
요청하지 않고 저장된 결과를 사용할 수 있습니다. 이 기능은 불필요한 API
호출을 줄이는 데 도움이 됩니다.

`show_spinner=False`는 이 캐시 함수가 실행될 때 Streamlit의 기본
스피너를 표시하지 않도록 합니다.

## 6-8. 과제 하나의 제출 상태 조회: `_fetch_status()`

``` python
def _fetch_status(token: str, assign_id: int) -> str:
    try:
        res = call_api(
            token,
            "mod_assign_get_submission_status",
            assignid=assign_id
        )
        sub = (res.get("lastattempt") or {}).get("submission") or {}

        return SUBMITTED if sub.get("status") == "submitted" else PENDING

    except Exception:
        return UNKNOWN
```

특정 과제의 제출 상태를 조회하는 함수입니다.

1.  `mod_assign_get_submission_status` API를 호출합니다.
2.  `assignid`에 조회할 과제의 ID를 전달합니다.
3.  응답에서 `lastattempt` 안의 `submission` 정보를 확인합니다.
4.  제출 상태가 `"submitted"`이면 `SUBMITTED`를 반환합니다.
5.  그 외의 상태이면 `PENDING`을 반환합니다.
6.  API 요청 실패 등 예외가 발생하면 `UNKNOWN`을 반환합니다.

`(res.get("lastattempt") or {})`처럼 작성한 이유는 해당 값이 없거나
`None`인 경우에도 다음 단계에서 `.get()`을 호출할 수 있도록 빈
딕셔너리로 대체하기 위해서입니다.

이 함수는 오류가 발생해도 프로그램 전체가 중단되지 않도록 해당 과제의
상태를 `확인불가`로 처리합니다.

## 6-9. 여러 과제의 제출 상태 병렬 조회: `get_submission_statuses()`

``` python
@st.cache_data(ttl=300, show_spinner=False)
def get_submission_statuses(token: str, assign_ids: tuple) -> dict:
    with ThreadPoolExecutor(MAX_WORKERS) as ex:
        return dict(zip(
            assign_ids,
            ex.map(lambda i: _fetch_status(token, i), assign_ids)
        ))
```

여러 과제의 제출 상태를 조회하는 함수입니다.

과제마다 API 요청을 순서대로 실행하면 과제 수가 많을수록 대기 시간이
길어질 수 있습니다. 이 함수는 `ThreadPoolExecutor`를 사용해 여러 요청을
병렬로 처리합니다.

### 코드의 핵심

-   `ThreadPoolExecutor(MAX_WORKERS)`: 최대 8개의 작업자를 가진 스레드
    풀을 생성합니다.
-   `ex.map(...)`: `assign_ids`에 들어 있는 과제 ID마다
    `_fetch_status()`를 실행합니다.
-   `lambda i: _fetch_status(token, i)`: 과제 ID 하나를 받아 해당 과제의
    제출 상태를 조회합니다.
-   `zip(assign_ids, ...)`: 과제 ID와 조회 결과를 짝지어 줍니다.
-   `dict(...)`: 결과를 딕셔너리로 변환합니다.

결과는 다음과 같은 형태입니다.

``` python
{
    101: "✅ 제출",
    102: "❌ 미제출",
    103: "❔ 확인불가"
}
```

이 함수에도 5분 캐싱이 적용되어 같은 토큰과 과제 ID 목록으로 반복 조회할
때 불필요한 요청을 줄입니다.

------------------------------------------------------------------------

## 6-10. 긴급도 계산: `urgency()`

``` python
def urgency(hours_left: float) -> str:
    return next(
        (label for limit, label in URGENCY_LEVELS if hours_left <= limit),
        "🟢 여유"
    )
```

마감까지 남은 시간을 기준으로 긴급도 문구를 반환합니다.

`URGENCY_LEVELS`를 순서대로 확인하며 남은 시간이 기준값 이하인 첫 번째
항목을 선택합니다.

예를 들어 다음과 같이 동작합니다.

``` python
urgency(10)    # 🔴 24시간 이내
urgency(48)    # 🟠 3일 이내
urgency(120)   # 🟡 7일 이내
urgency(200)   # 🟢 여유
```

`next()`는 조건에 맞는 첫 번째 결과를 반환하며, 조건에 맞는 값이 하나도
없으면 마지막에 지정한 `"🟢 여유"`를 반환합니다.

## 6-11. 과제 한 개의 표시 정보 생성: `make_row()`

``` python
def make_row(course, name, due, now, status, memo="", url=None):
    remaining = due - now
    hours = remaining.total_seconds() / 3600

    if hours < 0:
        return None

    sec = remaining.seconds

    return {
        "강의": course,
        "과제명": name,
        "마감일": due,
        "남은시간(h)": hours,
        "남은 시간": f"{remaining.days}일 {sec // 3600}시간 {sec % 3600 // 60}분",
        "긴급도": urgency(hours),
        "제출상태": status,
        "메모": memo,
        "주소": url or None
    }
```

과제 하나의 정보를 화면에 표시하기 편한 딕셔너리로 변환합니다.

### 남은 시간 계산

-   `remaining = due - now`: 마감 시각에서 현재 시각을 빼 남은 시간을
    구합니다.
-   `remaining.total_seconds()`: 남은 시간을 초 단위로 변환합니다.
-   `/ 3600`: 초를 시간 단위로 변환합니다.
-   `remaining.days`: 남은 기간의 일(day) 부분을 가져옵니다.
-   `remaining.seconds`: 남은 기간의 초 부분을 가져옵니다.

남은 시간이 음수라면 이미 마감된 과제이므로 `None`을 반환합니다.

### 반환되는 데이터

  항목          내용
  ------------- ---------------------------------------
  강의          과제가 속한 강의 이름
  과제명        과제의 이름
  마감일        과제 마감 날짜와 시간
  남은시간(h)   계산된 남은 시간(시간 단위 숫자)
  남은 시간     사람이 읽기 쉬운 일·시간·분 표시
  긴급도        남은 시간에 따라 계산된 긴급도
  제출상태      제출, 미제출, 확인불가
  메모          직접 추가한 과제의 메모
  주소          과제 페이지 또는 사용자가 입력한 링크

`남은시간(h)`는 필터와 통계 계산에 사용하고, `남은 시간`은 화면에 읽기
쉬운 문자열로 표시하는 데 사용합니다.

------------------------------------------------------------------------

## 6-12. 전체 과제 데이터 가공: `build_dataframe()`

``` python
def build_dataframe(courses: list, token: str, manual: list) -> pd.DataFrame:
    now = datetime.now(KST)
    rows = []
```

사이버캠퍼스에서 가져온 과제와 사용자가 직접 추가한 과제를 하나의 표로
합치는 핵심 데이터 처리 함수입니다.

### ① 현재 시각과 결과 목록 준비

-   `datetime.now(KST)`: 한국 표준시 기준 현재 시각을 가져옵니다.
-   `rows = []`: 과제별 정보를 저장할 빈 리스트를 생성합니다.

### ② 직접 추가한 과제 처리

``` python
for m in manual:
    try:
        due = datetime.fromisoformat(m["due"]).replace(tzinfo=KST)
    except (KeyError, ValueError):
        continue

    rows.append(make_row(
        m.get("course") or "기타",
        m.get("name", "과제명 없음"),
        due,
        now,
        SUBMITTED if m.get("done") else PENDING,
        m.get("memo", ""),
        m.get("url")
    ))
```

JSON 파일에서 읽어온 직접 추가 과제를 처리합니다.

-   `m["due"]`: 저장된 마감 날짜와 시간입니다.
-   `datetime.fromisoformat()`: ISO 형식의 문자열을 `datetime` 객체로
    변환합니다.
-   `.replace(tzinfo=KST)`: 해당 날짜·시간에 한국 시간대 정보를
    지정합니다.
-   `KeyError`, `ValueError`: 마감 정보가 없거나 날짜 형식이 잘못된
    항목은 건너뜁니다.
-   `m.get("course") or "기타"`: 강의명이 없거나 빈 값이면 `기타`로
    표시합니다.
-   `m.get("name", "과제명 없음")`: 과제명이 없을 때 기본 문구를
    사용합니다.
-   `m.get("done")`: 완료 여부에 따라 제출 또는 미제출 상태를
    지정합니다.
-   `memo`, `url`: 메모와 링크가 있으면 함께 전달합니다.

이렇게 만든 과제 정보도 `make_row()`를 거쳐 공통 형식으로 저장합니다.

### ③ 사이버캠퍼스 과제 중 진행 중인 항목 선별

``` python
active = [
    (c.get("fullname", "강의명 없음"), a)
    for c in courses
    for a in c.get("assignments", [])
    if a.get("duedate")
    and datetime.fromtimestamp(a["duedate"], KST) > now
]
```

서버에서 받은 강의 목록을 순회하며 마감이 지나지 않은 과제만 `active`에
모읍니다.

-   `c.get("fullname", "강의명 없음")`: 강의 이름을 가져옵니다.
-   `c.get("assignments", [])`: 해당 강의의 과제 목록을 가져옵니다.
-   `a.get("duedate")`: 마감 시각 정보가 있는지 확인합니다.
-   `datetime.fromtimestamp(a["duedate"], KST)`: 서버에서 받은 Unix
    타임스탬프를 한국 시간 기준 날짜·시간으로 변환합니다.
-   `> now`: 마감 시각이 현재 시각보다 뒤에 있는 과제만 선택합니다.

따라서 마감 정보가 없거나 이미 마감된 사이버캠퍼스 과제는 이 단계에서
제외됩니다.

### ④ 제출 상태 일괄 조회

``` python
statuses = get_submission_statuses(
    token,
    tuple(a["id"] for _, a in active)
)
```

선별한 과제의 ID를 튜플로 만들어 제출 상태 조회 함수에 전달합니다.

이 과정에서 과제마다 개별적으로 화면을 구성하기 전에 제출 상태를 먼저
조회합니다. 병렬 조회와 캐싱을 이용해 반복 요청에 따른 대기 시간을
줄입니다.

### ⑤ 사이버캠퍼스 과제 정보 생성

``` python
for course_name, a in active:
    url = (
        f"{BASE_URL}/mod/assign/view.php?id={a['cmid']}"
        if a.get("cmid") else None
    )

    rows.append(make_row(
        course_name,
        a.get("name", "과제명 없음"),
        datetime.fromtimestamp(a["duedate"], KST),
        now,
        statuses.get(a["id"], UNKNOWN),
        url=url
    ))
```

각 과제의 강의명, 과제명, 마감일, 제출 상태, 바로가기 주소를
`make_row()`에 전달합니다.

`cmid`가 존재하면 해당 과제의 사이버캠퍼스 페이지 주소를 만듭니다.
`cmid`가 없으면 주소를 `None`으로 둡니다.

`statuses.get(a["id"], UNKNOWN)`은 해당 과제의 상태 조회 결과가
딕셔너리에 없을 때 `확인불가`를 기본값으로 사용합니다.

### ⑥ DataFrame 생성 및 마감일 정렬

``` python
df = pd.DataFrame([r for r in rows if r])

return df.sort_values("마감일", ignore_index=True) if not df.empty else df
```

-   `[r for r in rows if r]`: `None`으로 반환된 과제 항목을 제거합니다.
-   `pd.DataFrame(...)`: 과제 딕셔너리 목록을 Pandas 표로 변환합니다.
-   `sort_values("마감일")`: 마감일이 빠른 과제가 위에 오도록
    정렬합니다.
-   `ignore_index=True`: 정렬 후 인덱스를 0부터 다시 지정합니다.
-   `df.empty`: 데이터가 없으면 정렬하지 않고 빈 DataFrame을 반환합니다.

이 함수가 끝나면 사이버캠퍼스 과제와 직접 추가 과제가 동일한 표 구조로
합쳐집니다.

------------------------------------------------------------------------

## 6-13. 캐시 초기화 및 화면 다시 실행: `reset_and_rerun()`

``` python
def reset_and_rerun(logout: bool = False):
    if logout:
        st.session_state.token = None

    st.cache_data.clear()
    st.rerun()
```

새로고침이나 로그아웃 버튼을 눌렀을 때 화면과 캐시를 갱신하는
함수입니다.

-   `logout=True`인 경우 세션에 저장된 로그인 토큰을 `None`으로
    변경합니다.
-   `st.cache_data.clear()`는 Streamlit 데이터 캐시를 비웁니다.
-   `st.rerun()`은 프로그램을 다시 실행해 화면을 갱신합니다.

일반 새로고침에서는 로그인 토큰을 유지하고, 로그아웃에서는 토큰을
초기화한다는 차이가 있습니다.

------------------------------------------------------------------------

# 7. Streamlit 화면 구성 및 사용자 기능

## 7-1. 페이지 기본 설정

``` python
st.set_page_config(
    page_title="JJ 과제",
    page_icon="📚",
    layout="wide"
)
st.title("📚 과제 확인")
st.session_state.setdefault("token", None)
```

-   `set_page_config()`: 브라우저 탭 제목, 아이콘, 화면 레이아웃을
    설정합니다.
-   `layout="wide"`: 넓은 화면 레이아웃을 사용합니다.
-   `st.title()`: 프로그램의 메인 제목을 표시합니다.
-   `session_state.setdefault("token", None)`: 세션에 `token` 값이
    없으면 `None`으로 초기화합니다.

`st.session_state`는 Streamlit에서 화면이 다시 실행되어도 사용자 세션에
필요한 값을 유지하는 데 사용됩니다. 이 프로그램에서는 로그인 토큰을
저장합니다.

## 7-2. 사이드바 로그인 화면

``` python
with st.sidebar:
    st.header("🔐 로그인")

    if st.session_state.token is None:
        with st.form("login_form"):
            username = st.text_input("학번")
            password = st.text_input("비밀번호", type="password")

            if st.form_submit_button("로그인", use_container_width=True):
                try:
                    with st.spinner("로그인 중..."):
                        st.session_state.token = login(username, password)
                    st.rerun()
                except Exception as e:
                    st.error(f"로그인 실패: {e}")
```

로그인하지 않은 상태에서는 사이드바에 학번과 비밀번호 입력창을
표시합니다.

-   `st.sidebar`: 화면 왼쪽의 사이드바 영역을 지정합니다.
-   `st.form()`: 여러 입력값을 하나의 제출 단위로 묶습니다.
-   `st.text_input()`: 학번과 비밀번호를 입력받습니다.
-   `type="password"`: 비밀번호 입력 내용을 화면에서 가립니다.
-   `st.form_submit_button()`: 로그인 폼을 제출합니다.
-   `st.spinner()`: 로그인 요청 중 진행 상태를 표시합니다.
-   `login()`: 실제 토큰 발급을 수행합니다.
-   `st.session_state.token`: 발급된 토큰을 현재 세션에 저장합니다.
-   `st.rerun()`: 로그인 이후 화면을 다시 실행합니다.
-   `st.error()`: 로그인 실패 메시지를 표시합니다.

## 7-3. 로그인 후 버튼

``` python
else:
    st.success("로그인됨")

    if st.button("🔄 새로고침", use_container_width=True):
        reset_and_rerun()

    if st.button("로그아웃", use_container_width=True):
        reset_and_rerun(logout=True)
```

로그인에 성공하면 로그인 완료 메시지와 새로고침·로그아웃 버튼을
표시합니다.

-   새로고침: 캐시를 비우고 화면을 다시 실행하지만 토큰은 유지합니다.
-   로그아웃: 토큰을 초기화하고 캐시를 비운 다음 화면을 다시 실행합니다.

## 7-4. 로그인하지 않은 사용자의 접근 제한

``` python
if st.session_state.token is None:
    st.info("사이버캠퍼스 데이터를 확인하려면 로그인을 해주세요.")
    st.stop()
```

로그인 토큰이 없으면 안내 문구를 표시하고 `st.stop()`으로 이후 코드
실행을 중단합니다.

따라서 로그인하지 않은 상태에서는 강의 및 과제 정보를 요청하지 않습니다.

## 7-5. 강의 목록 가져오기 및 오류 처리

``` python
token = st.session_state.token
manual = load_manual()

try:
    with st.spinner("과제 목록을 불러오는 중..."):
        courses = get_assignments(token)
except Exception as e:
    st.error(f"데이터를 가져오는 중 오류가 발생했습니다: {e}")
    st.stop()

course_names = sorted({
    c["fullname"] for c in courses if c.get("fullname")
})
```

-   `token`: 현재 로그인 세션의 토큰을 가져옵니다.
-   `manual`: 직접 추가한 과제 목록을 JSON 파일에서 읽습니다.
-   `get_assignments(token)`: 사이버캠퍼스 강의 및 과제 목록을
    요청합니다.
-   `try-except`: API 요청 중 오류가 발생하면 오류를 표시하고 이후
    실행을 중단합니다.
-   `course_names`: 강의 이름을 중복 없이 모은 뒤 가나다순으로
    정렬합니다.

`course_names`는 직접 과제를 추가할 때 기존 강의를 선택하는 메뉴에
사용됩니다.

------------------------------------------------------------------------

## 7-6. 과제 직접 추가하기

화면의 `과제 직접 추가하기` 영역은 사이버캠퍼스에 등록되지 않은 과제를
사용자가 직접 기록하는 기능입니다.

입력 항목은 다음과 같습니다.

  입력 항목          설명
  ------------------ -----------------------------------------
  강의               기존 강의 목록에서 선택하거나 직접 입력
  강의명 직접 입력   기존 목록에 없는 강의명 입력
  과제명             직접 등록할 과제 이름(필수)
  마감 날짜          과제의 마감 날짜
  마감 시간          과제의 마감 시간
  관련 링크          과제와 관련된 웹 주소(선택)
  메모               과제에 대한 추가 설명(선택)

### 강의 선택

``` python
course_choice = a1.selectbox(
    "강의",
    ["(직접 입력)"] + course_names
)
course_custom = a2.text_input("강의명 직접 입력")
```

기존 강의 목록을 선택할 수 있도록 `selectbox`를 사용합니다. 목록 맨 앞에
`(직접 입력)`을 넣어 새로운 강의명도 등록할 수 있도록 합니다.

### 마감 날짜와 시간

``` python
due_date = d1.date_input("마감 날짜", value=date.today())
due_time = d2.time_input("마감 시간", value=time(23, 59))
```

-   `date_input()`: 날짜 입력을 받습니다. 기본값은 오늘입니다.
-   `time_input()`: 시간을 입력받습니다. 기본값은 23시 59분입니다.

### 과제 저장

``` python
if st.form_submit_button("추가", type="primary"):
    if name.strip():
        course_val = (
            course_custom.strip()
            if course_choice == "(직접 입력)"
            else course_choice
        )

        manual.append({
            "id": uuid.uuid4().hex,
            "course": course_val or "기타",
            "name": name.strip(),
            "due": datetime.combine(due_date, due_time).isoformat(),
            "url": url.strip(),
            "memo": memo.strip(),
            "done": False
        })

        save_manual(manual)
        st.rerun()
    else:
        st.warning("과제명을 입력해주세요.")
```

추가 버튼을 누르면 과제명을 먼저 확인합니다.

-   `name.strip()`: 과제명 앞뒤의 공백을 제거합니다.
-   `uuid.uuid4().hex`: 과제마다 고유한 ID를 생성합니다.
-   `datetime.combine(due_date, due_time)`: 날짜와 시간을 하나의
    `datetime` 객체로 합칩니다.
-   `.isoformat()`: 날짜와 시간을 JSON에 저장하기 쉬운 문자열로
    변환합니다.
-   `done: False`: 새로 추가한 과제는 처음에 미완료 상태로 등록합니다.
-   `save_manual(manual)`: 변경된 전체 과제 목록을 JSON 파일에
    저장합니다.
-   `st.rerun()`: 저장된 내용을 반영하기 위해 화면을 다시 실행합니다.

과제명이 비어 있으면 저장하지 않고 경고 메시지를 표시합니다.

------------------------------------------------------------------------

## 7-7. 직접 추가한 과제 관리

``` python
if manual:
    with st.expander(f"✍️ 직접 추가한 과제 관리 ({len(manual)}개)"):
        for m in sorted(manual, key=lambda x: x["due"]):
            ...
```

직접 추가한 과제가 하나 이상 있을 때 관리 영역을 표시합니다.

-   `if manual`: 직접 추가한 과제가 있는지 확인합니다.
-   `st.expander()`: 클릭해 열고 닫을 수 있는 영역을 만듭니다.
-   `sorted(manual, key=lambda x: x["due"])`: 마감 날짜가 빠른 순서로
    과제를 정렬합니다.
-   `st.columns([1, 6, 1])`: 완료 체크박스, 과제 정보, 삭제 버튼의
    공간을 나눕니다.

### 완료 상태 변경

``` python
done = c1.checkbox(
    "완료",
    value=m.get("done", False),
    key=f"done_{m['id']}"
)

if done != m.get("done", False):
    m["done"] = done
    save_manual(manual)
    st.rerun()
```

체크박스를 선택하거나 해제하면 해당 과제의 `done` 값을 변경하고 JSON
파일에 저장합니다.

`key=f"done_{m['id']}"`는 과제마다 다른 체크박스 키를 부여합니다. 여러
과제가 있어도 각 체크박스를 구분할 수 있습니다.

### 완료된 과제 표시

``` python
title = f"~~{m['name']}~~" if done else f"**{m['name']}**"
```

완료된 과제는 취소선으로, 완료하지 않은 과제는 굵은 글씨로 표시합니다.

### 과제 삭제

``` python
if c3.button("🗑️ 삭제", key=f"del_{m['id']}"):
    save_manual([
        x for x in manual
        if x["id"] != m["id"]
    ])
    st.rerun()
```

삭제 버튼을 누르면 해당 ID를 가진 과제를 제외한 나머지 목록을 다시
저장합니다.

이때도 과제별로 고유한 버튼 키를 사용해 어떤 과제를 삭제할지 구분합니다.

------------------------------------------------------------------------

## 7-8. 전체 과제 데이터 생성 및 오류 처리

``` python
try:
    with st.spinner("제출 상태를 확인하는 중..."):
        df = build_dataframe(courses, token, manual)
except Exception as e:
    st.error(f"데이터 구성 오류: {e}")
    st.stop()
```

사이버캠퍼스 과제와 직접 추가한 과제를 합쳐 화면에 표시할 DataFrame을
생성합니다.

처리 중 오류가 발생하면 오류 메시지를 표시하고 이후 화면 출력을
중단합니다.

``` python
if df.empty:
    st.success("현재 진행 중인 과제가 없습니다. 🎉")
    st.stop()
```

진행 중인 과제가 하나도 없다면 안내 메시지를 출력하고 나머지 통계와
목록은 표시하지 않습니다.

------------------------------------------------------------------------

## 7-9. 핵심 수치(KPI) 표시

``` python
hours = df["남은시간(h)"]

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("수강 강의", len(courses))
c2.metric("진행 과제", len(df))
c3.metric("미제출", int((df["제출상태"] == PENDING).sum()))
c4.metric("🔴 24h 이내", int((hours <= 24).sum()))
c5.metric("🟡 7일 이내", int((hours <= 168).sum()))
```

과제 목록 위에 현재 과제 현황을 숫자로 표시합니다.

  항목        계산 방법
  ----------- -------------------------------------------
  수강 강의   `len(courses)`로 강의 수 계산
  진행 과제   `len(df)`로 현재 DataFrame의 과제 수 계산
  미제출      제출 상태가 `PENDING`인 행의 개수
  24h 이내    남은 시간이 24시간 이하인 과제 수
  7일 이내    남은 시간이 168시간 이하인 과제 수

### Pandas 연산 설명

-   `df["제출상태"] == PENDING`: 각 행의 제출 상태가 미제출인지 비교해
    True/False를 만듭니다.
-   `.sum()`: True에 해당하는 행의 수를 계산합니다.
-   `(hours <= 24).sum()`: 남은 시간이 24시간 이하인 과제의 수를
    계산합니다.
-   `int(...)`: 결과를 정수로 변환합니다.

이 수치는 현재 `df`에 포함된 과제를 기준으로 계산합니다. 따라서 마감이
지난 과제는 통계에 포함되지 않습니다.

------------------------------------------------------------------------

## 7-10. 과제 목록 필터링

``` python
st.subheader("📋 과제 목록")

f1, f2, f3 = st.columns(3)

sel_courses = f1.multiselect(
    "강의 필터",
    sorted(df["강의"].unique())
)
sel_urgency = f2.multiselect(
    "긴급도 필터",
    sorted(df["긴급도"].unique())
)
only_pending = f3.checkbox("미제출만 보기")
```

과제 목록에서 필요한 과제만 확인할 수 있도록 세 가지 필터를 제공합니다.

1.  **강의 필터**: 선택한 강의의 과제만 표시합니다.
2.  **긴급도 필터**: 선택한 긴급도에 해당하는 과제만 표시합니다.
3.  **미제출만 보기**: 체크하면 미제출 상태의 과제만 표시합니다.

### 필터 조건 적용

``` python
mask = pd.Series(True, index=df.index)

if sel_courses:
    mask &= df["강의"].isin(sel_courses)

if sel_urgency:
    mask &= df["긴급도"].isin(sel_urgency)

if only_pending:
    mask &= df["제출상태"] == PENDING
```

-   `pd.Series(True, index=df.index)`: 모든 행을 우선 표시 대상으로
    설정합니다.
-   `.isin(sel_courses)`: 각 행의 강의명이 선택한 강의 목록에 포함되는지
    확인합니다.
-   `.isin(sel_urgency)`: 긴급도가 선택한 항목에 포함되는지 확인합니다.
-   `mask &= 조건`: 기존 조건과 새 조건을 AND 방식으로 결합합니다.

즉, 여러 필터를 동시에 선택하면 **모든 조건을 만족하는 과제만**
표시됩니다.

아무 필터도 선택하지 않으면 처음 설정한 True 값이 유지되므로 전체 과제가
표시됩니다.

------------------------------------------------------------------------

## 7-11. 최종 과제 표 출력

``` python
st.dataframe(
    df.loc[
        mask,
        ["긴급도", "제출상태", "과제명", "강의",
         "마감일", "남은 시간", "메모", "주소"]
    ],
    use_container_width=True,
    hide_index=True,
    column_config={
        "마감일": st.column_config.DatetimeColumn(
            format="YYYY-MM-DD HH:mm"
        ),
        "주소": st.column_config.LinkColumn(
            "바로가기",
            display_text="열기"
        )
    }
)
```

필터링한 결과를 Streamlit 표로 출력합니다.

-   `df.loc[mask, [...]]`: 조건에 맞는 행과 화면에 보여줄 열만
    선택합니다.
-   `use_container_width=True`: 표가 화면 너비를 최대한 사용하도록
    합니다.
-   `hide_index=True`: DataFrame의 행 번호를 숨깁니다.
-   `DatetimeColumn`: 마감일을 `YYYY-MM-DD HH:mm` 형식으로 표시합니다.
-   `LinkColumn`: 주소를 일반 문자열 대신 클릭할 수 있는 링크로
    표시합니다.
-   `display_text="열기"`: 링크의 실제 주소 대신 `열기`라는 문구를
    표시합니다.

표에는 긴급도, 제출 상태, 과제명, 강의, 마감일, 남은 시간, 메모,
바로가기 링크가 표시됩니다.

## 7-12. 마지막 조회 시각

``` python
st.caption(
    f"마지막 조회: {datetime.now(KST):%Y-%m-%d %H:%M:%S}"
)
```

화면 하단에 현재 한국 시각을 표시합니다. 사용자가 과제 정보를 마지막으로
확인한 시점을 파악하는 데 도움이 됩니다.

------------------------------------------------------------------------

# 8. 데이터 처리 구조 정리

프로그램에서 과제 정보는 크게 두 경로로 들어옵니다.

  구분          사이버캠퍼스 과제       직접 추가한 과제
  ------------- ----------------------- ---------------------------
  데이터 출처   사이버캠퍼스 API        `my_assignments.json`
  강의명        API 응답의 강의 정보    사용자가 선택 또는 입력
  과제명        API 응답                사용자가 입력
  마감일        API의 Unix 타임스탬프   사용자가 입력한 날짜·시간
  제출 상태     제출 상태 API 조회      완료 체크박스 값
  링크          과제의 `cmid`로 생성    사용자가 입력
  메모          별도 입력 없음          사용자가 입력
  저장 방식     서버에서 조회           로컬 JSON 파일

두 경로의 과제는 `make_row()`를 통해 공통 형식으로 변환됩니다. 이후
하나의 Pandas DataFrame으로 합쳐져 같은 정렬·필터·표시 과정을 거칩니다.

------------------------------------------------------------------------

# 9. 오류 처리 및 성능 개선 요소

## 오류 처리

-   로그인 요청의 HTTP 오류를 `raise_for_status()`로 확인합니다.
-   로그인 응답에 토큰이 없으면 서버 오류 메시지를 표시합니다.
-   API 응답에 Moodle의 `exception`이 있으면 예외를 발생시킵니다.
-   과제별 제출 상태 조회가 실패하면 프로그램 전체를 중단하는 대신
    `확인불가`로 표시합니다.
-   직접 추가한 과제 파일이 없거나 JSON 형식이 잘못된 경우 빈 목록으로
    시작합니다.
-   과제 데이터 생성 또는 전체 목록 조회에 실패하면 화면에 오류를
    표시하고 실행을 중단합니다.

## 성능 관련 요소

1.  **HTTP 세션 재사용**: `requests.Session()`을 사용해 요청에 같은 세션
    객체를 활용합니다.
2.  **API 결과 캐싱**: `st.cache_data(ttl=300)`으로 과제 목록과 제출
    상태 조회 결과를 5분 동안 캐싱합니다.
3.  **병렬 요청**: `ThreadPoolExecutor`로 여러 과제의 제출 상태를 동시에
    확인합니다.
4.  **마감 과제 선별**: 제출 상태를 조회하기 전에 마감이 지난 과제를
    제외합니다. 따라서 이미 마감된 과제에 대한 제출 상태 요청을
    줄입니다.

------------------------------------------------------------------------

# 10. 사용 시 주의사항 및 현재 코드의 범위

-   사이버캠퍼스 계정으로 로그인할 수 있어야 하며, 서버가 정상적으로
    응답해야 합니다.
-   로그인 토큰은 `st.session_state`에 저장됩니다. 이 코드는 별도의 영구
    로그인 정보 저장 기능을 구현하지 않습니다.
-   직접 추가한 과제는 프로그램 파일과 같은 폴더의
    `my_assignments.json`에 저장됩니다. 해당 파일을 삭제하면 직접 추가한
    과제 정보도 사라집니다.
-   `my_assignments.json`은 일반 JSON 파일이므로 민감한 내용을 메모에
    저장하지 않는 것이 좋습니다.
-   사이버캠퍼스 과제의 제출 상태는 API 응답에 의존합니다. 조회가
    실패하면 `확인불가`로 표시됩니다.
-   제공된 코드에서는 제출 상태가 정확히 `"submitted"`인 경우에만 제출로
    판단하고, 그 외 상태는 미제출로 표시합니다. 조회 자체가 실패한
    경우는 확인불가입니다.
-   직접 추가한 과제는 완료 체크박스 값을 제출 상태로 사용합니다. 이는
    사이버캠퍼스에 실제 제출했는지를 서버에서 검증한 결과가 아닙니다.
-   현재 코드는 마감이 지난 과제를 목록에서 제외합니다. 마감이 지난
    과제의 기록을 별도로 보관하거나 표시하는 기능은 구현되어 있지
    않습니다.
-   직접 추가한 과제의 날짜 문자열은 `datetime.fromisoformat()`으로 읽고
    한국 시간대 정보를 지정합니다. 이 프로그램은 사용자가 입력한
    날짜·시간을 한국 현지 시각으로 다루는 것을 전제로 합니다.

------------------------------------------------------------------------

# 11. 핵심 함수 빠른 정리

  ----------------------------------------------------------------------------------
  함수                                           역할
  ---------------------------------------------- -----------------------------------
  `load_manual()`                                JSON 파일에서 직접 추가한 과제를
                                                 불러옵니다.

  `save_manual(items)`                           직접 추가한 과제 목록을 JSON 파일에
                                                 저장합니다.

  `login(username, password)`                    사이버캠퍼스에 로그인해 토큰을
                                                 발급받습니다.

  `call_api(token, wsfunction, **params)`        Moodle 웹서비스 API를 공통 방식으로
                                                 호출합니다.

  `get_assignments(token)`                       강의 및 과제 목록을 가져옵니다.

  `_fetch_status(token, assign_id)`              과제 하나의 제출 상태를 조회합니다.

  `get_submission_statuses(token, assign_ids)`   여러 과제의 제출 상태를 병렬로
                                                 조회합니다.

  `urgency(hours_left)`                          남은 시간에 따른 긴급도를
                                                 반환합니다.

  `make_row(...)`                                과제 하나의 정보를 표에 넣을
                                                 딕셔너리로 만듭니다.

  `build_dataframe(courses, token, manual)`      온라인 과제와 직접 추가 과제를 합쳐
                                                 정렬된 DataFrame을 만듭니다.

  `reset_and_rerun(logout=False)`                캐시를 초기화하고 화면을 다시
                                                 실행합니다.
  ----------------------------------------------------------------------------------

------------------------------------------------------------------------

# 12. 마무리

이 프로그램은 전주대학교 사이버캠퍼스의 과제 정보를 자동으로 가져와 제출
상태와 마감 시간을 한곳에서 확인할 수 있도록 만든 과제 확인
프로그램입니다.

사이버캠퍼스 API를 통한 자동 조회 기능과 사용자가 직접 과제를 기록하는
기능을 함께 제공하며, 마감일 정렬·긴급도 분류·필터링·요약 수치를 통해
현재 처리해야 할 과제를 빠르게 파악할 수 있습니다.

핵심 데이터 처리 흐름은 다음과 같습니다.

**로그인 및 토큰 발급 → 과제 정보 조회 → 제출 상태 확인 → 남은 시간 계산
→ 데이터 통합 및 정렬 → 필터링 및 화면 표시**
