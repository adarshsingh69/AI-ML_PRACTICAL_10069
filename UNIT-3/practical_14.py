
# Practical 14: University Course Advisory System

# Available Elective Courses
courses = {
    "Artificial Intelligence": ["python", "logic", "problem solving"],
    "Machine Learning": ["python", "mathematics", "statistics"],
    "Web Development": ["html", "css", "javascript"],
    "Data Science": ["python", "statistics", "mathematics"],
    "Cyber Security": ["networking", "programming", "security"]
}

# Student Interests and Skills
interests = ["artificial intelligence", "data science"]
skills = ["python", "mathematics", "statistics"]

# Course Recommendation
print("University Course Advisory System")
print("Recommended Elective Courses:")

for course, requirements in courses.items():
    score = 0

    for skill in skills:
        if skill in requirements:
            score += 1

    for interest in interests:
        if interest.lower() in course.lower():
            score += 2

    if score >= 2:
        print(course, "- Score:", score)


# Output

# University Course Advisory System
# Recommended Elective Courses:
# Artificial Intelligence - Score: 2
# Machine Learning - Score: 2
# Data Science - Score: 5

