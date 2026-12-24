import streamlit as st
import pandas as pd

st.title("내 데이터 살펴보기")
file = st.file_uploader("CSV 올리기", "csv")

if file:
    df = pd.read_csv(file)
    st.dataframe(df.head())
    st.write("전체 행 수:", len(df))

    col = st.selectbox("열 선택", df.columns)
    st.subheader(f"{col} 값별 개수")
    st.bar_chart(df[col].value_counts())

    nums = df.select_dtypes("number")
    st.subheader("숫자 열 평균")
    st.write(nums.mean())

    st.subheader("값 골라 보기")
    value = st.selectbox("값 선택", df[col].unique())
    result = df[df[col] == value]
    st.dataframe(result)
 
    csv = result.to_csv(index=False).encode("utf-8-sig")
    st.download_button("결과 내려받기", csv, "result.csv")
    st.subheader("결측치 확인")
    st.write(df.isnull().sum())
        st.subheader("결측치 비율(%)")
    st.write((df.isnull().mean() * 100).round(2))
