def analyze_risk(answer: str):
    risks = []
    if "可能" in answer:
        risks.append("方案存在不确定性")
    if "依赖" in answer:
        risks.append("存在外部依赖风险")
    return risks
