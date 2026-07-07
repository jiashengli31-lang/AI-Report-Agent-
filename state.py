from typing import TypedDict, List, Annotated
import operator

# 这就是多个智能体共享的“白板”数据结构
class ReportState(TypedDict):
    topic: str                      # 用户输入的主题
    outline: str                    # Planner生成的提纲
    research_notes: Annotated[List[str], operator.add]  # 搜集到的资料（可以不断追加）
    draft: str                      # 当前的草稿
    review_comments: str            # 审稿人的修改意见
    revision_count: int             # 记录修改的次数，防止死循环
