from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Table Tennis Training Recommendation API")


class RecommendRequest(BaseModel):
    level: str
    goal: str
    frequency: int
    weakness: str
    place: str


@app.get("/")
def root():
    return {"message": "Table Tennis Training Recommendation API is running"}


@app.post("/recommend")
def recommend(data: RecommendRequest):
    routine = []
    reasons = []
    tips = []

    if data.level == "초급":
        routine.append("기본 포핸드/백핸드 랠리 15분")
        routine.append("정확한 자세로 임팩트 연습 10분")
        reasons.append("초급자는 기술의 다양성보다 기본 자세와 안정성이 중요합니다.")
    elif data.level == "중급":
        routine.append("포핸드 드라이브 연속 공격 연습 15분")
        routine.append("코스 전환 랠리 연습 15분")
        reasons.append("중급자는 코스 변화와 공격 연결 능력을 높이는 것이 중요합니다.")
    else:
        routine.append("3구 공격 패턴 연습 20분")
        routine.append("실전 게임 상황별 전술 연습 20분")
        reasons.append("상급자는 단순 기술보다 실전 패턴과 전술 완성도가 중요합니다.")

    if data.goal == "서브 향상":
        routine.append("짧은 서브/긴 서브 코스별 50개 연습")
        tips.append("서브는 회전보다 먼저 길이와 코스 조절을 안정화하는 것이 좋습니다.")
    elif data.goal == "공격력 향상":
        routine.append("드라이브 연결 후 마무리 공격 연습")
        tips.append("공격 연습 시 무리한 강타보다 정확한 타점 유지가 중요합니다.")
    elif data.goal == "수비 안정":
        routine.append("블록과 커트 수비 반복 연습")
        tips.append("수비에서는 라켓 각도와 공의 높이 조절이 핵심입니다.")
    else:
        routine.append("실전 경기 3세트 후 약점 기록")
        tips.append("실전 감각 향상을 위해 경기 후 실수 유형을 기록하는 것이 좋습니다.")

    if data.weakness == "리시브":
        routine.append("상대 서브를 가정한 리시브 코스 선택 연습")
        reasons.append("리시브가 약하면 경기 초반 실점이 많아질 수 있습니다.")
    elif data.weakness == "백핸드":
        routine.append("백핸드 쇼트/드라이브 반복 연습")
    elif data.weakness == "풋워크":
        routine.append("좌우 이동 후 포핸드 연결 연습")
    else:
        routine.append("약점 상황을 포함한 1:1 랠리 연습")

    if data.frequency <= 1:
        tips.append("주 1회 훈련이라면 많은 기술보다 핵심 기술 1~2개에 집중하는 것이 좋습니다.")
    elif data.frequency <= 3:
        tips.append("주 2~3회 훈련은 기본기와 실전 연습을 나누어 진행하기 좋습니다.")
    else:
        tips.append("훈련 횟수가 많으므로 하루는 가볍게 회복 중심으로 진행하는 것이 좋습니다.")

    return {
        "title": f"{data.level}자를 위한 {data.goal} 중심 탁구 루틴",
        "routine": routine,
        "reasons": reasons,
        "tips": tips,
        "place_note": f"{data.place} 환경에 맞춰 훈련 강도를 조절하세요."
    }   