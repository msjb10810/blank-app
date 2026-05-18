import streamlit as st

# 웹 앱의 제목과 간단한 설명
st.title("🔢 세 정수 중 가장 큰 수 찾기")
st.write("세 개의 정수를 입력하면 최소 두 번의 비교를 통해 가장 큰 수를 찾아냅니다.")

# 1. 원본의 input()을 스트림릿의 숫자 입력창(number_input)으로 변경
num1 = st.number_input("첫 번째 정수 입력", value=0, step=1)
num2 = st.number_input("두 번째 정수 입력", value=0, step=1)
num3 = st.number_input("세 번째 정수 입력", value=0, step=1)

# 결과를 보여줄 버튼 생성
if st.button("가장 큰 수 확인하기"):
    
    # ---------------- [ 원본 로직 유지 ] ----------------
    if num1 > num2:
        if num1 > num3:
            st.success(f"가장 큰 수는 **{num1}**입니다.")  # print 대신 st.success 사용
        else:
            st.success(f"가장 큰 수는 **{num3}**입니다.")
    else:
        if num2 > num3:
            st.success(f"가장 큰 수는 **{num2}**입니다.")
        else:
            st.success(f"가장 큰 수는 **{num3}**입니다.")
    # ----------------------------------------------------
