from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from state import ReportState
import os
from dotenv import load_dotenv

load_dotenv()

# 使用常见的通义千问、DeepSeek或OpenAI都可以。这里按你原代码保留 deepseek-chat
llm = ChatOpenAI(model="deepseek-chat", temperature=0.7)

def planner_node(state: ReportState):
    """规划师：根据主题生成大纲"""
    print("--- [规划师] 正在生成大纲 ---")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个资深的报告规划师。请根据用户提供的主题，给出一个清晰的结构大纲。"),
        ("user", "主题：{topic}")
    ])
    chain = prompt | llm
    res = chain.invoke({"topic": state["topic"]})
    return {"outline": res.content}

def researcher_node(state: ReportState):
    """研究员：根据大纲联网搜索资料（这里调用大模型总结知识库）"""
    print("--- [研究员] 正在搜集资料 ---")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个杰出的研究员。请根据报告的主题和大纲，提供相关的背景资料、数据和详细信息。"),
        ("user", "主题：{topic}\n大纲：\n{outline}")
    ])
    chain = prompt | llm
    res = chain.invoke({"topic": state["topic"], "outline": state["outline"]})
    return {"research_notes": [res.content]}

def writer_node(state: ReportState):
    """主笔：根据大纲和资料写文章"""
    print("--- [主笔] 正在撰写初稿 ---")
    notes = "\n\n".join(state.get("research_notes", []))
    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个专业的主笔。请根据提供的大纲和研究资料，写出一篇完整、逻辑严密、专业的报告草稿。"),
        ("user", "大纲：\n{outline}\n\n参考资料：\n{notes}\n\n如有审阅意见，请参考修改：{review_comments}")
    ])
    chain = prompt | llm
    res = chain.invoke({
        "outline": state["outline"], 
        "notes": notes,
        "review_comments": state.get("review_comments", "无")
    })
    return {"draft": res.content}

def reviewer_node(state: ReportState):
    """审稿人：评价文章，决定是否打回重写"""
    print("--- [审稿人] 正在审阅文章 ---")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个严苛的文章审稿人。请审查以下草稿，判断是否合格（如逻辑是否清晰、是否符合主题）。如果合格，请在第一行回复“APPROVED”。如果不合格，请在第一行回复“REJECTED”，并在后续行说明修改意见。"),
        ("user", "主题：{topic}\n\n草稿：\n{draft}")
    ])
    chain = prompt | llm
    res = chain.invoke({"topic": state["topic"], "draft": state["draft"]})
    
    content = res.content
    if "APPROVED" in content[:20]:
        return {"review_comments": "APPROVED"}
    else:
        return {"review_comments": content, "revision_count": state.get("revision_count", 0) + 1}
