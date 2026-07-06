# -*- coding: utf-8 -*-
import streamlit as st
# 注释写清楚，文件名是utils.py，不是unils！！
# 注意文件名是utils.py，函数generate_xiaohongshu保留不变
from unils import generate_xiaohongshu


st.header("爆款小红书AI写作助手 ✏️")
with st.sidebar:
    # OpenAI文字全部替换为智谱
    zhipu_api_key = st.text_input("请输入智谱API密钥：", type="password")
    # 链接换成智谱官网
    st.markdown("[获取智谱API密钥](https://open.bigmodel.cn/user/key)")

theme = st.text_input("主题")
submit = st.button("开始写作")

if submit and not zhipu_api_key:
    st.info("请输入你的智谱API密钥")
    st.stop()
if submit and not theme:
    st.info("请输入生成内容的主题")
    st.stop()
if submit:
    with st.spinner("AI正在努力创作中，请稍等..."):
        # 传参变量同步改成zhipu_api_key
        result = generate_xiaohongshu(theme, zhipu_api_key)
    st.divider()
    left_column, right_column = st.columns(2)
    with left_column:
        st.markdown("##### 小红书标题1")
        st.write(result.titles[0])
        st.markdown("##### 小红书标题2")
        st.write(result.titles[1])
        st.markdown("##### 小红书标题3")
        st.write(result.titles[2])
        st.markdown("##### 小红书标题4")
        st.write(result.titles[3])
        st.markdown("##### 小红书标题5")
        st.write(result.titles[4])
    with right_column:
        st.markdown("##### 小红书正文")
        st.write(result.content)