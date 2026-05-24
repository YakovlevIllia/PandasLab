import pandas as pd

students = pd.read_csv("students.csv")
scores = pd.read_csv("scores.csv")

names = []
math_scores = []
physics_scores = []
informatics_scores = []
average_scores = []

for i in students.index:
    student_id = students.loc[i, "student_id"]
    name = students.loc[i, "name"]
    student_scores = scores[scores["student_id"] == student_id]
    names.append(name)

    math = student_scores[student_scores["subject"] == "Math"]["score"]
    if len(math) > 0:
        math_scores.append(math.iloc[0])
    else:
        math_scores.append(None)
    
    physics = student_scores[student_scores["subject"] == "Physics"]["score"]
    if len(physics) > 0:
        physics_scores.append(physics.iloc[0])
    else:
        physics_scores.append(None)
    
    informatics = student_scores[student_scores["subject"] == "Informatics"]["score"]
    if len(informatics) > 0:
        informatics_scores.append(informatics.iloc[0])
    else:
        informatics_scores.append(None)

    average = student_scores["score"].sum()/len(student_scores)
    average_scores.append(average)

result = pd.DataFrame({"name": names, "Math": math_scores, "Physics": physics_scores, "Informatics": informatics_scores, "average_score": average_scores,})
result = result.sort_values("average_score", ascending=False)

print(result)