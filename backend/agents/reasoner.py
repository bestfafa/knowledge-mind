def reason(question, docs):
    context = "\n".join(docs)
    return f"基于知识：{context}，对问题：{question} 的分析结果"
