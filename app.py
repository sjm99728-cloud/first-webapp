import streamlit as st                        # 웹앱 도구
import pandas as pd                           # 표 다루는 도구

st.title("내 데이터 살펴보기")                 # 앱 제목
file = st.file_uploader("CSV 올리기", "csv")   # 파일 올리는 칸

if file:                                      # 파일을 올렸다면
    df = pd.read_csv(file)                    # CSV 읽기
    st.dataframe(df.head())                   # 앞 5줄 보기
    st.write("전체 행 수:", len(df))           # 전체 줄 수 보기
    col = st.selectbox("열 선택", df.columns)  # 볼 열 고르기
    st.subheader(f"{col} 값별 개수")           # 차트 제목
    st.bar_chart(df[col].value_counts())      # 막대 차트
    nums = df.select_dtypes("number")         # 숫자 열만 고르기
    st.subheader("숫자 열 평균")               # 소제목
    st.write(nums.mean())                     # 평균 보기
    st.subheader("값 골라 보기")                    # 소제목
    value = st.selectbox("값 선택", df[col].unique())  # 위에서 고른 열의 값 고르기
    result = df[df[col] == value]                   # 그 값인 줄만 남기기
    st.dataframe(result)                            # 결과 표 보기
 csv = result.to_csv(index=False).encode("utf-8-sig")  # 결과를 CSV로 바꾸기 (한글 안 깨짐)
    st.download_button("결과 내려받기", csv, "result.csv")   # 내려받기 버튼
