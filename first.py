import streamlit as st
import pandas as pd

st.title("学生 小钟 数字档案")
st.divider()

st.subheader("🔑 基础信息")
st.write(f"**学生ID**：NTD-2025-001")
st.write(f"**注册时间**：2025-12-11"f"**精神状态**：<span style='color:green'>✔ 正常</span>", unsafe_allow_html=True)
st.write(f"**当前位置**：实训108**安全等级**：<span style='color:green'>绝密</span>", unsafe_allow_html=True)
st.divider()


# --------------------------
# 3. 技能矩阵模块
# --------------------------
st.subheader("📊 技能矩阵")
skill_cols = st.columns(3)

# 技能1：C++
with skill_cols[0]:
    st.title('C语言', help='点我查看')
    st.write(f"<h2>95%</h2>", unsafe_allow_html=True)
    st.write("<span style='color:green'>↑ +2%</span>", unsafe_allow_html=True)

# 技能2：Python
with skill_cols[1]:
    st.title('Python', help='点我查看')
    st.write(f"<h2>87%</h2>", unsafe_allow_html=True)
    st.write("<span style='color:red'>↓ -1%</span>", unsafe_allow_html=True)

# 技能3：Java
with skill_cols[2]:
    st.title('Java', help='点我查看')
    st.write(f"<h2>68%</h2>", unsafe_allow_html=True)
    st.write("<span style='color:red'>↓ -10%</span>", unsafe_allow_html=True)

# 课程进度
st.write("**Streamlit课程进度**")
st.progress(45, text="45%")
st.divider()

# 4. 任务日志（Table）
st.header("📋 任务日志")
task_data = {
    "日期": ["2023-10-01", "2023-10-12", "2023-10-20"],
    "任务": ["学生信息管理系统", "模型部署", "数据可视化展示"],
    "状态": ["● 进行中", "● 已完成", "✖ 未完成"],
    "难度": ["★★☆☆☆", "★★★☆☆", "★★★★☆"]
}
task_df = pd.DataFrame(task_data)
st.table(task_df)


# 5. 最新代码成果（Code）
st.header("💻 最新代码成果")
code_content = """
def detect_villain(ally):
    if ally:
        detect_villain(ally[:-1])
    return "ACCESS GRANTED"

await lb_code()
"""
st.code(code_content, language="python")


# 6. 系统状态（Markdown）
st.markdown("---")
st.markdown("""
- **SYSTEM MESSAGE**: 下一个任务链已加载。
- **STATUS**: 模型部署 已完成
- **CONTROLL**: 2025-03-01 12:42:48
- **系统状态**: 在线 | 链接状态: 已加密
""")
