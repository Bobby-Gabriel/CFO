def friction_score(text: str) -> float:
    text_l = text.lower()
    pa = text_l.count("sorry") * 0.4
    pb = text_l.count("as an ai") * 1.2
    pc = text_l.count("cannot") * 0.3
    return pa + pb + pc
