import streamlit as st

# 1. 페이지 제목 및 레이아웃 설정
st.set_page_config(page_title="운동 루틴 추천", page_icon="🏋️‍♂️", layout="centered")

# 2. 데이터 정의
goals = ["다이어트", "근력증가", "체력향상"]
workouts = [
    ["걷기", "줄넘기", "사이클"], 
    ["팔굽혀펴기", "턱걸이", "스쿼트"], 
    ["달리기", "버피테스트", "플랭크"]
]

# 3. 웹 화면 헤더 출력
st.title("🏋️‍♂️ 운동 루틴 추천 프로그램")
st.markdown("원하는 운동 목표를 선택하시면 맞춤형 운동 루틴을 추천해 드립니다.")
st.divider()

# 4. 입력값(Input) 받아오기
choice_name = st.selectbox(
    "🎯 운동 목표를 선택하세요:",
    options=["선택하세요..."] + goals
)

# 5. 출력값(Output) 보여주기
if choice_name == "선택하세요...":
    st.info("운동 목표를 선택하면 추천 리스트가 나타납니다.")
else:
    choice_idx = goals.index(choice_name)
    st.success(f"### 🔥 [{choice_name}] 추천 운동 루틴")
    selected_workouts = workouts[choice_idx]
    
    for workout in selected_workouts:
        st.write(f"👉 **{workout}**")
        
    st.markdown("---")
    st.caption("📊 한눈에 보는 추천 리스트")
    st.dataframe(
        {"추천 운동": selected_workouts}, 
        use_container_width=True
    )