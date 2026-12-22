# day01 - var, string, f-string, num

name = "Thoufeeq"
role = "Associate Data Engineer"
company = "Saama"
exp_years = 1.5
daily_tables = 120
core_skills = "Snowflake SQL"
learning_now = "Python, Spark and Git"

#f-string
intro = f"Hi, I'm {name} - {role} at {company}."
print(intro)

print(f"I have {exp_years} years of experience and load {daily_tables}+ tables daily.")
print(f"My core skill is {core_skills}. Now learning: {learning_now}.")

#numbers
tables_per_week = daily_tables * 7
print(f"That's about {tables_per_week} table loads per week.")

#string methods 
print(name.title())
print(core_skills.lower())
print(f"Name length: {len(name)} characters")
print(len([1,20,24,50]))
print(len(core_skills))