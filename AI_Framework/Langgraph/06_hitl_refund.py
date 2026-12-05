from typing import Literal, TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class RefundState(TypedDict):
    order_id: str
    amount: float
    approved: bool
    status: str


def check_and_review_refund(state: RefundState) -> dict:
    amount = state["amount"]

    # Auto-approve small refunds; pause for human approval above $25
    if amount <= 25:
        return {"approved": True}

    decision: bool = interrupt(
        {
            "order_id": state["order_id"],
            "amount": amount,
            "message": f"Approve ${amount:.2f} refund for {state['order_id']}?",
        }
    )
    return {"approved": bool(decision)}


def route_refund(state: RefundState) -> Literal["issue_refund", "reject_refund"]:
    return "issue_refund" if state["approved"] else "reject_refund"


def issue_refund(state: RefundState) -> dict:
    return {"status": f"Refund of ${state['amount']:.2f} issued for {state['order_id']}."}


def reject_refund(state: RefundState) -> dict:
    return {"status": f"Refund of ${state['amount']:.2f} rejected for {state['order_id']}."}


builder = StateGraph(RefundState)
builder.add_node("check_and_review_refund", check_and_review_refund)
builder.add_node("issue_refund", issue_refund)
builder.add_node("reject_refund", reject_refund)

builder.add_edge(START, "check_and_review_refund")
builder.add_conditional_edges("check_and_review_refund", route_refund)
builder.add_edge("issue_refund", END)
builder.add_edge("reject_refund", END)

graph = builder.compile(checkpointer=InMemorySaver())

# Run 1: High-amount refund ($120) -> pauses at interrupt()
config_1 = {"configurable": {"thread_id": "refund-ord-501"}}
paused = graph.invoke(
    {"order_id": "ORD-501", "amount": 120.0, "approved": False, "status": "pending"},
    config=config_1,
)
print("Paused payload:", paused["__interrupt__"])

# Resume Run 1 with human approval (True)
resumed = graph.invoke(Command(resume=True), config=config_1)
print("Final state (approved):", resumed)

# Run 2: Low-amount refund ($15) -> skips interrupt and finishes automatically
config_2 = {"configurable": {"thread_id": "refund-ord-502"}}
user_input = input("Approved : ")
auto_done = graph.invoke(
    {"order_id": "ORD-502", "amount": 56.0, "approved": user_input, "status": "pending"},
    config=config_2,
)
print("Final state (auto):", auto_done)