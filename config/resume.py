from personals import *
import json

###################################################### CONFIGURE YOUR RESUME HERE ######################################################

# Path to your default resume (make sure the PDF exists in this path)
default_resume_path = "C:\\Users\\kaush\\Downloads\\RESUME.pdf"  # Replace with actual file path

# Optional: Resume headline or basic info for automated fields
resume_headline = json.dumps({
    "first_name": first_name,
    "last_name": last_name,
    "current_city": current_city,
    "education": "B.Tech in Computer Science, VIT Chennai, CGPA: 8.28/10",
    "skills": ["Java", "Python", "C++", "React.js", "Node.js", "Next.js", "Tailwind CSS", "MongoDB", "MySQL", "Docker", "AWS"],
    "experience": ["Software Development Intern — Apoliums Infotech (May–Jun 2025)"],
    "projects": ["File Tracking System", "NPTEL Practice Platform", "Design Resources Hub"]
})
