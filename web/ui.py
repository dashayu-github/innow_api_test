# web/ui.py
import streamlit as st
import requests

st.title("API 自动化测试平台")

env = st.selectbox("选择环境", ["dev", "test", "prod"])
case = st.text_input("输入用例文件（可空）", "")

if st.button("开始执行"):
    res = requests.post(
        "http://localhost:8010/run",
        json={"environment": env, "testcase": case}
    )
    st.write("执行结果：", res.json())
    st.success("点击左侧 Allure 报告查看结果")
