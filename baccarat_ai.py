
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="百家樂 AI 算牌神器", layout="wide")

st.title("🎲 百家樂 AI 算牌神器 (手機版)")

# 輸入歷史局
history_input = st.text_area(
    "請輸入歷史局結果 (B=莊, P=閒, T=和，用逗號分隔)",
    value="B,P,B,P,T,B,P"
)
history = [x.strip().upper() for x in history_input.split(",") if x.strip()]

# 分析最近幾局
last_n = st.number_input("分析最近幾局？", min_value=1, max_value=len(history), value=min(5,len(history)))
recent_history = history[-last_n:]

# 統計表
def stats_table(history):
    table = []
    for result in history:
        size = "大" if result == "T" else "小"
        if result == "B":
            sd = "雙"
        elif result == "P":
            sd = "單"
        else:
            sd = "和"
        table.append({"結果": result, "大小": size, "單雙": sd})
    return pd.DataFrame(table)

df = stats_table(recent_history)
st.subheader("📊 最近局統計表")
st.dataframe(df)

# 熱冷號統計圖
heatmap = df['結果'].value_counts()
st.subheader("🔥 熱冷號統計")
fig1, ax1 = plt.subplots()
heatmap.plot(kind='bar', color=['red','blue','green'], ax=ax1)
ax1.set_ylabel("出現次數")
st.pyplot(fig1)

# 大小 / 單雙統計圖
size_count = df['大小'].value_counts()
sd_count = df['單雙'].value_counts()
st.subheader("📈 大小 / 單雙統計")
fig2, (ax2, ax3) = plt.subplots(1,2, figsize=(10,4))
size_count.plot(kind='bar', color=['orange','purple'], ax=ax2)
ax2.set_ylabel("次數")
ax2.set_title("大小統計")
sd_count.plot(kind='bar', color=['cyan','magenta','grey'], ax=ax3)
ax3.set_ylabel("次數")
ax3.set_title("單雙統計")
st.pyplot(fig2)

# 連莊 / 連閒統計
def streaks(history):
    streaks = {"莊": [], "閒": []}
    current = {"type": None, "count": 0}
    for r in history:
        if r == "B":
            if current["type"] == "B":
                current["count"] += 1
            else:
                if current["type"] == "B":
                    streaks["莊"].append(current["count"])
                current = {"type": "B", "count": 1}
        elif r == "P":
            if current["type"] == "P":
                current["count"] += 1
            else:
                if current["type"] == "P":
                    streaks["閒"].append(current["count"])
                current = {"type": "P", "count": 1}
        else:
            if current["type"] == "B":
                streaks["莊"].append(current["count"])
            elif current["type"] == "P":
                streaks["閒"].append(current["count"])
            current = {"type": None, "count": 0}
    if current["type"] == "B":
        streaks["莊"].append(current["count"])
    elif current["type"] == "P":
        streaks["閒"].append(current["count"])
    return streaks

streak_data = streaks(recent_history)
st.subheader("🔗 連莊 / 連閒統計")
st.write(streak_data)

# 歷史路珠走勢圖
st.subheader("🎨 歷史路珠走勢圖")
color_map = {"B":"red", "P":"blue", "T":"green"}
colors = [color_map[x] for x in recent_history]
fig3, ax4 = plt.subplots(figsize=(12,2))
ax4.scatter(range(1,len(recent_history)+1), [1]*len(recent_history), c=colors, s=300)
ax4.set_yticks([])
ax4.set_xticks(range(1,len(recent_history)+1))
ax4.set_title("紅=莊, 藍=閒, 綠=和")
st.pyplot(fig3)

# 簡單下注建議
def advice(history):
    if len(history) < 2:
        return "資料不足，無建議"
    last = history[-1]
    second_last = history[-2]
    if last == second_last and last != "T":
        return f"建議追 {last}"
    else:
        return "建議觀望"

st.subheader("💡 本局下注建議")
st.info(advice(recent_history))
