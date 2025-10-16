###################################################### LINKEDIN SEARCH PREFERENCES ######################################################

# These Sentences are Searched in LinkedIn
search_terms = [
    "Software Engineer",
    "Software Developer",
    "Java Developer",
    "Front End Developer",
    "Full Stack Developer",
    "React Developer",
    "Nodejs Developer",
    "Web Developer"
    "MERN Stack Developer"
]

# Search location, will be filled in "City, state, or zip code" search box.
# Change to your preferred locations. Multiple searches can be added in `search_terms`.
search_location = "India"  

# After how many number of applications in current search should the bot switch to next search?
switch_number = 30  

# Randomize search order
randomize_search_order = False  

# >>>>>>>>>>> Job Search Filters <<<<<<<<<<<
sort_by = "Most recent"                # "Most recent", "Most relevant" or ("" to not select) 
date_posted = "Past week"              # "Any time", "Past month", "Past week", "Past 24 hours" 
salary = ""                             # Leave empty, unless you want to filter salary

easy_apply_only = True                  # Only apply to Easy Apply jobs

# Filter by experience level and job type
experience_level = ["Entry level"]     # Focus on entry-level jobs
job_type = ["Full-time"]               # Full-time roles
on_site = ["Remote", "Hybrid"]         # Prefer remote or hybrid; remove if not needed

# Additional filters (leave empty if not filtering)
companies = []                         # Leave empty to search all
location = []                          # Optional specific locations
industry = []                          # Optional industries
job_function = []                      # Optional job functions
job_titles = []                        # Optional specific job titles
benefits = []                          # Optional benefits
commitments = []                       # Optional commitments

# Skip jobs with these words in JD or company about section
about_company_bad_words = ["Crossover"]
about_company_good_words = []
bad_words = ["US Citizen","USA Citizen","No C2C","No Corp2Corp",".NET","Embedded Programming","PHP","Ruby","CNC"]

# Security clearance and education filters
security_clearance = False
did_masters = False                     # Set False as you have B.Tech
current_experience = 0                  # Entry-level, set to 0 years

# >>>>>>>>>>> RELATED SETTINGS <<<<<<<<<<<
pause_after_filters = True              # Pause to review filters before bot starts applying

under_10_applicants = False        # True or False, Note: True or False are case-sensitive
in_your_network = False            # True or False, Note: True or False are case-sensitive
fair_chance_employer = False       # True or False, Note: True or False are case-sensitive