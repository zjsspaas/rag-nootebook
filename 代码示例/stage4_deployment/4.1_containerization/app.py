"""
Streamlit Web应用示例
功能：RAG系统的Web界面
"""

import streamlit as st
import sys
from pathlib import Path

# 添加项目路径
sys.path.append(str(Path(__file__).parent.parent.parent))

st.set_page_config(
    page_title="RAG智能问答系统",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 RAG智能问答系统")
st.markdown("---")

st.info("""
这是一个简化的Web应用示例。

完整实现需要：
1. 实现RAG系统类
2. 加载向量数据库
3. 集成LLM模型

完整代码请参考教学手册 4.1-容器化部署.md
""")

question = st.text_input("请输入您的问题：")

if st.button("提问"):
    if question:
        st.success(f"您的问题：{question}")
        st.info("（这里是答案显示区域，需要集成实际的RAG系统）")
    else:
        st.warning("请输入问题！")
