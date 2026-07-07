from langgraph.graph import StateGraph, END
from state import ReportState
from agents import planner_node, researcher_node, writer_node, reviewer_node

def should_continue(state: ReportState):
    """决定下一步去哪里"""
    comments = state.get("review_comments", "")
    revisions = state.get("revision_count", 0)
    
    # 如果审稿通过，或者修改次数大于等于2次，则结束
    if "APPROVED" in comments or revisions >= 2:
        return END
    # 否则打回给主笔重写
    return "writer"

def build_workflow():
    workflow = StateGraph(ReportState)
    
    workflow.add_node("planner", planner_node)
    workflow.add_node("researcher", researcher_node)
    workflow.add_node("writer", writer_node)
    workflow.add_node("reviewer", reviewer_node)
    
    workflow.set_entry_point("planner")
    workflow.add_edge("planner", "researcher")
    workflow.add_edge("researcher", "writer")
    workflow.add_edge("writer", "reviewer")
    
    # 条件边
    workflow.add_conditional_edges(
        "reviewer",
        should_continue,
        {
            END: END,
            "writer": "writer"
        }
    )
    
    return workflow.compile()
