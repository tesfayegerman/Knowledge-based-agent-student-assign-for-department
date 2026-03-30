# Department Recommendation System

# Step 0: Ask student basic info
full_name = input("Enter your full name: ")   # Takes student's full name as input
student_id = input("Enter your ID number: ") # Takes student's ID number as input

print("\nWelcome,", full_name)   # Prints welcome message with student name
print("Your ID:", student_id)    # Displays the student ID
print("♠️" * 40)                  # Prints a line separator (----)

# Step 1:  departments and their requirements
# I used the dictionary (A dictionary in Python is a data structure used to store data in pairs: a key and its value)
departments = {   # Dictionary to store all department data
    "Computer Science": {   # First department
        "skills": ["math", "programming"],   # Required skills
        "interest": "theory",                # Required interest
        "min_score": 70                      # Minimum score required
    },
    "Information Technology": {   # Second department
        "skills": ["networking", "hardware"],
        "interest": "systems",
        "min_score": 60
    },
    "Software Engineering": {   # Third department
        "skills": ["programming", "design"],
        "interest": "development",
        "min_score": 65
    },
    "Digital Technology": {   # Fourth department
        "skills": ["multimedia", "graphics"],
        "interest": "creative",
        "min_score": 55
    }
}

# Step 2: Take input from student


student_skills = input("Enter your skills use comma: ").lower().split(",")
# Takes skills as input, converts to lowercase, splits into list using comma

student_skills = [skill.strip() for skill in student_skills]
# Removes extra spaces from each skill (e.g., " programming " → "programming")

student_interest = input("Enter your interest: ").lower().strip()
# Takes interest, converts to lowercase, removes spaces

student_score = int(input("Enter your exam score: "))
# Takes score as input and converts it to integer


# Step 3: Calculate scores
results = {}   # Empty dictionary to store department scores

for dept, data in departments.items():   # Loop through each department
    score = 0   # Initialize score for each department

    # Rule 1: Skill matching
    for skill in student_skills:   # Loop through student skills
        if skill in data["skills"]:   # Check if skill matches department skills
            score += 2   # Add 2 points if matched

    # Rule 2: Interest matching
    if student_interest == data["interest"]:   # Check interest match
        score += 3   # Add 3 points if matched

    # Rule 3: Score check
    if student_score >= data["min_score"]:   # Check if score meets requirement
        score += 5   # Add 5 points if condition is true

    # Rule 4: Ignore if score < 2
    if score >= 2:   # Only consider departments with score >= 2
        results[dept] = score   # Store department and its score
        
if not results:
    print("\n❌😰 No suitable department found.")
    print("👉 Reason: Low score and no matching skills or interest.")
    exit()

# Step 4
max_score = max(results.values())

# Step 4: Find best department
max_score = max(results.values())  
# Finds the highest score among all departments

best_departments = [dept for dept, sc in results.items() if sc == max_score]
# Creates a list of departments that have the highest score

# Step 5: Display result
print("\n" + "*" * 40)   # Prints separator line
print("STUDENT INFORMATION")
print("Name:", full_name)   # Displays student name
print("ID:", student_id)    # Displays student ID

print("\nDepartment Scores:")
for dept, sc in results.items():   # Loop through results
    print(dept, ":", sc)   # Print each department and its score

print("\nRecommended Department(s):")
for dept in best_departments:   # Loop through best departments
    print("Congra 🎉🎊🤜🤛 You have join ", dept)   # Display recommended department(s)

print("✍️" * 40)   # Ending line separator
