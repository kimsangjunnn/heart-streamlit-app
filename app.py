import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Heart Failure Visualization",
    layout="wide"
)

st.title("5월 8일 과제")
st.write("현재 페이지의 모든 시각화 내용을 Streamlit으로 구현")

# =========================
# 1. 데이터 불러오기 및 병합
# =========================
st.header("1. 데이터 불러오기 및 병합")

df_a = pd.read_json("heart_failure_a.json")
df_b = pd.read_json("heart_failure_b.json")

df = pd.merge(df_a, df_b, on="person_id", how="inner")

dropped_num = (len(df_a) - len(df)) + (len(df_b) - len(df))

st.subheader("데이터 확인")
st.write("df_a 데이터 개수:", len(df_a))
st.write("df_b 데이터 개수:", len(df_b))
st.write("병합 후 df 데이터 개수:", len(df))
st.write("병합 과정에서 사라진 데이터 개수:", dropped_num)

st.dataframe(df.head())

lost_a = set(df_a["person_id"]) - set(df["person_id"])
lost_b = set(df_b["person_id"]) - set(df["person_id"])

st.write("df_a에는 있지만 병합 후 사라진 person_id")
st.write(lost_a)

st.write("df_b에는 있지만 병합 후 사라진 person_id")
st.write(lost_b)


# =========================
# 2. jointplot
# =========================
st.header("2. 박출계수와 나이의 상관관계")

st.write("""
- seaborn의 jointplot 활용
- x축: ejection_fraction
- y축: age
- hue: DEATH_EVENT
""")

fig1 = sns.jointplot(
    data=df,
    x="ejection_fraction",
    y="age",
    hue="DEATH_EVENT"
)

st.pyplot(fig1.fig)
plt.close(fig1.fig)


# =========================
# 3. violinplot
# =========================
st.header("3. 죽음과 당뇨, 흡연의 관계")

st.write("""
- seaborn의 violinplot 활용
- x축: DEATH_EVENT
- y축: platelets
- hue: smoking
- split: True
""")

fig2, ax2 = plt.subplots(figsize=(8, 6))

sns.violinplot(
    data=df,
    x="DEATH_EVENT",
    y="platelets",
    hue="smoking",
    split=True,
    ax=ax2
)

st.pyplot(fig2)
plt.close(fig2)


# =========================
# 4. histogram
# =========================
st.header("4. time 컬럼 histogram")

st.write("""
- seaborn의 histplot 활용
- x축: time
- bins: 20
- hue: DEATH_EVENT
""")

fig3, ax3 = plt.subplots(figsize=(8, 6))

sns.histplot(
    data=df,
    x="time",
    bins=20,
    hue="DEATH_EVENT",
    ax=ax3
)

st.pyplot(fig3)
plt.close(fig3)