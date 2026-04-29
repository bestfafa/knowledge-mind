from agents.retriever import retrieve_knowledge
from agents.reasoner import reason
from agents.risk_analyzer import analyze_risk

def run_pipeline(question: str):
    docs = retrieve_knowledge(question)
    answer = reason(question, docs)
    risk = analyze_risk(answer)

    return {
        "answer": answer,
        "risk": risk,
        "sources": docs
    }
