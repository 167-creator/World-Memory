
import streamlit as st

# 设置网页基本信息
st.set_page_config(
    page_title="World-Memory",
    page_icon="🌍",
    layout="wide"
)

# 网页标题
st.title("🌍 World-Memory")
st.subheader("记录你的世界，保存你的记忆")

st.divider()

# 左侧菜单
st.sidebar.title("我的世界记忆")

page = st.sidebar.radio(
    "功能菜单",
    [
        "世界地图",
        "地点管理",
        "照片管理",
        "旅行时间轴",
        "AI记忆助手"
    ]
)

# 根据选择显示不同内容
if page == "世界地图":
    st.header("🌍 我的旅行地图")
    st.info("地图功能即将开发！")

elif page == "地点管理":
    st.header("📍 地点管理")
    st.info("这里将来可以添加你去过的地方。")

elif page == "照片管理":
    st.header("📷 照片管理")
    st.info("这里将来可以上传旅行照片。")

elif page == "旅行时间轴":
    st.header("🕒 我的旅行时间轴")
    st.info("这里将来会展示你的旅行历史。")

elif page == "AI记忆助手":
    st.header("🤖 AI记忆助手")
    st.info("未来你可以和AI对话，寻找过去的旅行记忆。")

st.divider()

st.caption("World-Memory © 2026 | Your World, Your Memories")