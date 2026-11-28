# RAG - Knowledge Base se jawab dhoondna

def load_knowledge():
    try:
        with open("knowledge_base.txt", "r", encoding="utf-8") as f:
            return f.read()
    except:
        return ""

def search_knowledge(symptoms, knowledge):
    symptoms = symptoms.lower()
    lines = knowledge.split("\n")
    found = []
    for line in lines:
        for word in ["emergency", "fever", "child", "fracture", "general", "chest", "bukhar"]:
            if word in symptoms.lower() or word in line.lower():
                if line not in found and len(line) > 5:
                    found.append(line)
    if found:
        return "\n".join(found[:3])
    return "General Rules: BP, Sugar, Oxygen check karo."
