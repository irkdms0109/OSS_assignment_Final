# Table Tennis Training Recommendation App  
## 프로젝트 소개

이 프로젝트는 Streamlit 프론트엔드와 FastAPI 백엔드를 Docker 환경에서 실행하는 탁구 훈련 루틴 추천 웹 애플리케이션입니다.

사용자는 자신의 탁구 실력, 훈련 목표, 주당 훈련 가능 횟수, 약점, 훈련 장소를 입력할 수 있습니다.
FastAPI는 입력값을 바탕으로 추천 루틴을 생성하고, Streamlit은 FastAPI로부터 받은 결과를 화면에 출력합니다.




## 프로젝트 구조  
oss-final-recommend-app/  
│  
├── front/  
│   ├── app.py  
│   ├── requirements.txt  
│   └── Dockerfile  
│  
├── back/  
│   ├── main.py  
│   ├── requirements.txt  
│   └── Dockerfile  
│  
├── docker-compose.yml  
├── .gitignore  
└── README.md  


## 실행 방법

프로젝트 최상위 폴더에서 아래 명령어를 실행합니다.

sudo docker compose up --build -d

실행 중인 컨테이너를 확인합니다.

sudo docker ps


## 접속 주소

Streamlit 접속 주소:

http://EC2_PUBLIC_IP:8501

EC2 실행 시 FastAPI 문서 주소:

http://EC2_PUBLIC_IP:8000/docs


## 서비스 흐름

사용자 입력 → Streamlit → FastAPI 요청 → 추천 결과 생성 → JSON 응답 → Streamlit 화면 출력


## 실행 종료 방법
sudo docker compose down
