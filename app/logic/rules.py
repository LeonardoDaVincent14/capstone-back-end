def rule_based_recommendation(strand: str, grade: int):
    if strand.upper() == "STEM":
        return "Engineering"
    elif strand.upper() == "ABM":
        return "Business Administration"
    elif strand.upper() == "HUMSS":
        return "Psychology or Communication"
    elif strand.upper() == "TVL":
        return "Technical/Vocational Courses"
    return "General Studies"
