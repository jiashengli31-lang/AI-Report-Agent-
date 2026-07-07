from workflow import build_workflow
from dotenv import load_dotenv

load_dotenv()

def main():
    print("🚀 欢迎使用多智能体研报生成系统！")
    topic = input("请输入您想研究的主题（例如：人形机器人的未来）：")
    if not topic.strip():
        topic = "人形机器人的未来"
    
    app = build_workflow()
    
    initial_state = {
        "topic": topic,
        "outline": "",
        "research_notes": [],
        "draft": "",
        "review_comments": "",
        "revision_count": 0
    }
    
    print("\n[系统启动] 开始多智能体工作流...\n")
    final_draft = ""
    for output in app.stream(initial_state):
        for key, value in output.items():
            print(f"✅ 完成节点: {key}")
            if "draft" in value:
                final_draft = value["draft"]
            
    print("\n" + "="*50)
    print("🎉 研报生成完毕！最终成果如下：")
    print("="*50 + "\n")
    print(final_draft)

if __name__ == "__main__":
    main()
