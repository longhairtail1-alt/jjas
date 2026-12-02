import json
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, date, time
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import requests
import streamlit as st

# ───────────────────────── 설정 ─────────────────────────
BASE_URL = "https://cyber.jj.ac.kr"
TOKEN_URL = f"{BASE_URL}/login/token.php"
API_URL = f"{BASE_URL}/webservice/rest/server.php"
KST = ZoneInfo("Asia/Seoul")
MANUAL_FILE = Path(__file__).with_name("my_assignments.json")

SUBMITTED, PENDING, UNKNOWN = "✅ 제출", "❌ 미제출", "❔ 확인불가"
URGENCY_LEVELS = [(0, "⚫ 마감"), (24, "🔴 24시간 이내"), (72, "🟠 3일 이내"), (168, "🟡 7일 이내")]
MAX_WORKERS = 8

SESSION = requests.Session()  # 연결 재사용


# ───────────────────────── 저장/불러오기 ─────────────────────────
def load_manual() -> list:
    try:
        return json.loads(MANUAL_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_manual(items: list) -> None:
    MANUAL_FILE.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")


# ───────────────────────── API ─────────────────────────
def login(username: str, password: str) -> str:
    r = SESSION.post(TOKEN_URL, timeout=20, data={
        "username": username, "password": password, "service": "moodle_mobile_app"})
    r.raise_for_status()
    result = r.json()
    if "token" not in result:
        raise RuntimeError(result.get("error", "토큰 발급 실패"))
    return result["token"]


def call_api(token: str, wsfunction: str, **params):
    r = SESSION.post(API_URL, timeout=30, data={
        "wstoken": token, "wsfunction": wsfunction, "moodlewsrestformat": "json", **params})
    r.raise_for_status()
    result = r.json()
    if isinstance(result, dict) and "exception" in result:
        raise RuntimeError(result.get("message", "API 오류"))
    return result


@st.cache_data(ttl=300, show_spinner=False)
def get_assignments(token: str) -> list:
    result = call_api(token, "mod_assign_get_assignments")
    if not isinstance(result, dict):
        raise RuntimeError(f"예상하지 못한 응답: {result}")
    return result.get("courses", [])


def _fetch_status(token: str, assign_id: int) -> str:
    try:
        res = call_api(token, "mod_assign_get_submission_status", assignid=assign_id)
        sub = (res.get("lastattempt") or {}).get("submission") or {}
        return SUBMITTED if sub.get("status") == "submitted" else PENDING
    except Exception:
        return UNKNOWN


@st.cache_data(ttl=300, show_spinner=False)
def get_submission_statuses(token: str, assign_ids: tuple) -> dict:
    """여러 과제의 제출 상태를 병렬 조회 (순차 호출 대비 대폭 단축)"""
    with ThreadPoolExecutor(MAX_WORKERS) as ex:
        return dict(zip(assign_ids, ex.map(lambda i: _fetch_status(token, i), assign_ids)))


# ───────────────────────── 유틸 ─────────────────────────
def urgency(hours_left: float) -> str:
    return next((label for limit, label in URGENCY_LEVELS if hours_left <= limit), "🟢 여유")


def make_row(course, name, due, now, status, memo="", url=None):
    remaining = due - now
    hours = remaining.total_seconds() / 3600
    if hours < 0:
        return None
    sec = remaining.seconds
    return {
        "강의": course, "과제명": name, "마감일": due, "남은시간(h)": hours,
        "남은 시간": f"{remaining.days}일 {sec // 3600}시간 {sec % 3600 // 60}분",
        "긴급도": urgency(hours), "제출상태": status, "메모": memo, "주소": url or None,
    }


# ───────────────────────── 데이터 가공 ─────────────────────────
def build_dataframe(courses: list, token: str, manual: list) -> pd.DataFrame:
    now = datetime.now(KST)
    rows = []

    for m in manual:
        try:
            due = datetime.fromisoformat(m["due"]).replace(tzinfo=KST)
        except (KeyError, ValueError):
            continue
        rows.append(make_row(m.get("course") or "기타", m.get("name", "과제명 없음"), due, now,
                             SUBMITTED if m.get("done") else PENDING, m.get("memo", ""), m.get("url")))

    # 마감 안 지난 과제만 추린 뒤 상태를 한 번에 병렬 조회
    active = [(c.get("fullname", "강의명 없음"), a) for c in courses
              for a in c.get("assignments", [])
              if a.get("duedate") and datetime.fromtimestamp(a["duedate"], KST) > now]
    statuses = get_submission_statuses(token, tuple(a["id"] for _, a in active))

    for course_name, a in active:
        url = f"{BASE_URL}/mod/assign/view.php?id={a['cmid']}" if a.get("cmid") else None
        rows.append(make_row(course_name, a.get("name", "과제명 없음"),
                             datetime.fromtimestamp(a["duedate"], KST), now,
                             statuses.get(a["id"], UNKNOWN), url=url))

    df = pd.DataFrame([r for r in rows if r])
    return df.sort_values("마감일", ignore_index=True) if not df.empty else df


def reset_and_rerun(logout: bool = False):
    if logout:
        st.session_state.token = None
    st.cache_data.clear()
    st.rerun()


# ───────────────────────── UI ─────────────────────────
st.set_page_config(page_title="JJ 과제", page_icon="📚", layout="wide")
st.title("📚 과제 확인")
st.session_state.setdefault("token", None)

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
    else:
        st.success("로그인됨")
        if st.button("🔄 새로고침", use_container_width=True):
            reset_and_rerun()
        if st.button("로그아웃", use_container_width=True):
            reset_and_rerun(logout=True)

if st.session_state.token is None:
    st.info("사이버캠퍼스 데이터를 확인하려면 로그인을 해주세요.")
    st.stop()

token = st.session_state.token
manual = load_manual()

try:
    with st.spinner("과제 목록을 불러오는 중..."):
        courses = get_assignments(token)
except Exception as e:
    st.error(f"데이터를 가져오는 중 오류가 발생했습니다: {e}")
    st.stop()
course_names = sorted({c["fullname"] for c in courses if c.get("fullname")})

# ───────────── 과제 직접 추가 ─────────────
with st.expander("➕ 과제 직접 추가하기"):
    with st.form("add_assignment", clear_on_submit=True):
        a1, a2 = st.columns(2)
        course_choice = a1.selectbox("강의", ["(직접 입력)"] + course_names)
        course_custom = a2.text_input("강의명 직접 입력", placeholder="예: 팀 프로젝트")
        name = st.text_input("과제명 *")
        d1, d2 = st.columns(2)
        due_date = d1.date_input("마감 날짜", value=date.today())
        due_time = d2.time_input("마감 시간", value=time(23, 59))
        url = st.text_input("관련 링크 (선택)")
        memo = st.text_area("메모 (선택)", height=80)
        if st.form_submit_button("추가", type="primary"):
            if name.strip():
                course_val = course_custom.strip() if course_choice == "(직접 입력)" else course_choice
                manual.append({
                    "id": uuid.uuid4().hex, "course": course_val or "기타", "name": name.strip(),
                    "due": datetime.combine(due_date, due_time).isoformat(),
                    "url": url.strip(), "memo": memo.strip(), "done": False,
                })
                save_manual(manual)
                st.rerun()
            else:
                st.warning("과제명을 입력해주세요.")

# ───────────── 직접 추가한 과제 관리 ─────────────
if manual:
    with st.expander(f"✍️ 직접 추가한 과제 관리 ({len(manual)}개)"):
        for m in sorted(manual, key=lambda x: x["due"]):
            c1, c2, c3 = st.columns([1, 6, 1])
            done = c1.checkbox("완료", value=m.get("done", False), key=f"done_{m['id']}")
            if done != m.get("done", False):
                m["done"] = done
                save_manual(manual)
                st.rerun()
            title = f"~~{m['name']}~~" if done else f"**{m['name']}**"
            c2.markdown(f"{title} · {m['course']} · 마감 {m['due'][:16].replace('T', ' ')}")
            if c3.button("🗑️ 삭제", key=f"del_{m['id']}"):
                save_manual([x for x in manual if x["id"] != m["id"]])
                st.rerun()

try:
    with st.spinner("제출 상태를 확인하는 중..."):
        df = build_dataframe(courses, token, manual)
except Exception as e:
    st.error(f"데이터 구성 오류: {e}")
    st.stop()

if df.empty:
    st.success("현재 진행 중인 과제가 없습니다. 🎉")
    st.stop()

# ───────────── KPI ─────────────
hours = df["남은시간(h)"]
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("수강 강의", len(courses))
c2.metric("진행 과제", len(df))
c3.metric("미제출", int((df["제출상태"] == PENDING).sum()))
c4.metric("🔴 24h 이내", int((hours <= 24).sum()))
c5.metric("🟡 7일 이내", int((hours <= 168).sum()))

# ───────────── 목록 ─────────────
st.subheader("📋 과제 목록")
f1, f2, f3 = st.columns(3)
sel_courses = f1.multiselect("강의 필터", sorted(df["강의"].unique()))
sel_urgency = f2.multiselect("긴급도 필터", sorted(df["긴급도"].unique()))
only_pending = f3.checkbox("미제출만 보기")

mask = pd.Series(True, index=df.index)
if sel_courses:
    mask &= df["강의"].isin(sel_courses)
if sel_urgency:
    mask &= df["긴급도"].isin(sel_urgency)
if only_pending:
    mask &= df["제출상태"] == PENDING

st.dataframe(
    df.loc[mask, ["긴급도", "제출상태", "과제명", "강의", "마감일", "남은 시간", "메모", "주소"]],
    use_container_width=True,
    hide_index=True,
    column_config={
        "마감일": st.column_config.DatetimeColumn(format="YYYY-MM-DD HH:mm"),
        "주소": st.column_config.LinkColumn("바로가기", display_text="열기"),
    },
)
st.caption(f"마지막 조회: {datetime.now(KST):%Y-%m-%d %H:%M:%S}")
