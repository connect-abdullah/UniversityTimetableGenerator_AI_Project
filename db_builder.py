import csv
from collections import defaultdict

# CONFIGURATION
PROGRAMS = ["BSCS", "BSAI", "BSSE", "BSDS", "BSCYS"]
PROGRAM_CODES = {"BSCS": "CS", "BSAI": "AI", "BSSE": "SE", "BSDS": "DS", "BSCYS": "CY"}
SEMESTERS = 8
MAX_COURSES_PER_INSTRUCTOR = 8  # Maximum courses per faculty member

# DATABASE OF COURSES (Curriculum Logic)
# Format: (Course Name, Credit Hours, Is_Lab, [List of Programs], Lab_Of)
# "All" means every program takes it.
# Lab_Of links lab to its theory course (None for theory courses)
curriculum_db = {
    # --- SEMESTER 1 (Common) ---
    1: [
        ("ICT", 3, False, "All", None), ("ICT Lab", 1, True, "All", "ICT"),
        ("Calculus I", 3, False, "All", None),
        ("English Comp", 3, False, "All", None),
        ("App Physics", 3, False, ["BSCS", "BSAI", "BSDS"], None),
        ("Intro to SE", 3, False, ["BSSE"], None),
        ("Cyber Ethics", 3, False, ["BSCYS"], None)
    ],
    # --- SEMESTER 2 (Foundations) ---
    2: [
        ("Prog Fundamentals", 3, False, "All", None), ("PF Lab", 1, True, "All", "Prog Fundamentals"),
        ("Calculus II", 3, False, "All", None),
        ("Comm Skills", 3, False, "All", None),
        ("DLD", 3, False, ["BSCS", "BSAI", "BSCYS"], None), ("DLD Lab", 1, True, ["BSCS", "BSAI", "BSCYS"], "DLD"),
        ("Discrete Struct", 3, False, ["BSSE", "BSDS"], None)
    ],
    # --- SEMESTER 3 (Divergence) ---
    3: [
        ("OOP", 3, False, "All", None), ("OOP Lab", 1, True, "All", "OOP"),
        ("Data Structures", 3, False, ["BSCS", "BSSE", "BSDS"], None), ("DS Lab", 1, True, ["BSCS", "BSSE", "BSDS"], "Data Structures"),
        ("Lin Algebra", 3, False, "All", None),
        ("Intro to AI", 3, False, ["BSAI"], None),
        ("Comp Networks", 3, False, ["BSCYS"], None)
    ],
    # --- SEMESTER 4 (Core) ---
    4: [
        ("Database Sys", 3, False, "All", None), ("DB Lab", 1, True, "All", "Database Sys"),
        ("Op Systems", 3, False, ["BSCS", "BSSE", "BSCYS"], None), ("OS Lab", 1, True, ["BSCS", "BSSE", "BSCYS"], "Op Systems"),
        ("Stats & Prob", 3, False, "All", None),
        ("Analysis of Algo", 3, False, ["BSCS", "BSAI", "BSDS"], None)
    ],
    # --- SEMESTER 5 (Specialization) ---
    5: [
        ("Software Eng", 3, False, ["BSCS", "BSSE"], None),
        ("Machine Learning", 3, False, ["BSAI", "BSDS"], None), ("ML Lab", 1, True, ["BSAI", "BSDS"], "Machine Learning"),
        ("Web Eng", 3, False, ["BSSE"], None), ("Web Lab", 1, True, ["BSSE"], "Web Eng"),
        ("Info Security", 3, False, ["BSCYS"], None),
        ("Compiler Const", 3, False, ["BSCS"], None)
    ],
    # --- SEMESTER 6 (Advanced) ---
    6: [
        ("Computer Vision", 3, False, ["BSAI"], None),
        ("Big Data", 3, False, ["BSDS"], None),
        ("Net Security", 3, False, ["BSCYS"], None),
        ("Mobile Dev", 3, False, ["BSSE", "BSCS"], None),
        ("Num Computing", 3, False, "All", None)
    ],
    # --- SEMESTER 7 (Project I) ---
    7: [
        ("FYP-I", 3, False, "All", None),
        ("Prof Practices", 3, False, "All", None),
        ("Cloud Comp", 3, False, ["BSCS", "BSSE"], None),
        ("Deep Learning", 3, False, ["BSAI", "BSDS"], None),
        ("Ethical Hacking", 3, False, ["BSCYS"], None)
    ],
    # --- SEMESTER 8 (Project II) ---
    8: [
        ("FYP-II", 3, False, "All", None),
        ("Tech Writing", 3, False, "All", None),
        ("DevOps", 3, False, ["BSSE", "BSCS"], None),
        ("NLP", 3, False, ["BSAI"], None),
        ("Forensics", 3, False, ["BSCYS"], None)
    ]
}

# INSTRUCTORS DATABASE
FACULTY = [
    "Dr. Yasir", "Dr. Adnan", "Mr. Shoaib", "Ms. Hina", "Dr. Majid", 
    "Engr. Asim", "Ms. Sana", "Mr. Bilal", "Dr. Basit", "Mr. Jawad",
    "Ms. Sidra", "Dr. Ayesha", "Mr. Zaheer", "Hybrid Faculty"
]

def generate_deterministic_code(program, semester, course_index, is_lab):
    """Generate deterministic course code based on program, semester, and index."""
    prog_code = PROGRAM_CODES[program]
    prefix = "LAB" if is_lab else "CSC"
    # Format: CSC/AI101, LAB/AI101, etc.
    # Semester * 100 + course_index ensures uniqueness
    code_num = f"{semester}{course_index:02d}"
    return f"{prefix}{prog_code}{code_num}"

def get_instructor_with_least_load(instructor_loads, exclude_hybrid=False):
    """Get instructor with least courses assigned, respecting max load."""
    available = [inst for inst in FACULTY 
                 if instructor_loads[inst] < MAX_COURSES_PER_INSTRUCTOR]
    if exclude_hybrid:
        available = [inst for inst in available if "Hybrid" not in inst]
    
    if not available:
        # If all instructors are at max, use Hybrid Faculty
        return "Hybrid Faculty"
    
    # Return instructor with minimum load
    return min(available, key=lambda x: instructor_loads[x])

def generate_courses():
    print("Generating University Courses Database...")
    courses = []
    instructor_loads = defaultdict(int)
    
    # Track theory courses to link labs
    theory_courses = {}  # (program, semester, theory_name) -> instructor
    
    for prog in PROGRAMS:
        for sem in range(1, SEMESTERS + 1):
            if sem not in curriculum_db:
                continue
                
            subjects = curriculum_db[sem]
            course_index = 0  # Track position in semester for deterministic codes
            
            for subj_name, credits, is_lab, allowed_progs, lab_of in subjects:
                # Check if this program studies this subject
                if allowed_progs != "All" and prog not in allowed_progs:
                    continue
                
                course_index += 1
                
                # Generate deterministic course code
                full_code = generate_deterministic_code(prog, sem, course_index, is_lab)
                
                # Assign instructor
                if is_lab and lab_of:
                    # Lab course: use same instructor as theory
                    theory_key = (prog, sem, lab_of)
                    if theory_key in theory_courses:
                        instructor = theory_courses[theory_key]
                    else:
                        # Theory not found (shouldn't happen), assign normally
                        instructor = get_instructor_with_least_load(instructor_loads)
                        instructor_loads[instructor] += 1
                else:
                    # Theory course: assign instructor with load balancing
                    instructor = get_instructor_with_least_load(instructor_loads)
                    instructor_loads[instructor] += 1
                    # Store for lab linking
                    theory_key = (prog, sem, subj_name)
                    theory_courses[theory_key] = instructor
                
                # Determine class size
                if "Hybrid" in instructor:
                    size = 100  # Online class
                else:
                    size = 50
                
                # Format: Code, Name, Instructor, Size, IsLab, Program, Semester
                courses.append([
                    full_code,
                    subj_name,
                    instructor,
                    size,
                    "Yes" if is_lab else "No",
                    prog,
                    str(sem)
                ])
    
    # Write to CSV with header
    with open("/db/courses.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Course ID", "Course Name", "Instructor", "Size", "isLab", "Program", "Semester"])
        for row in courses:
            writer.writerow(row)
    
    print(f"Success! Generated {len(courses)} course entries in 'courses.csv'.")
    print(f"\nInstructor Load Distribution:")
    for inst in sorted(instructor_loads.keys()):
        print(f"  {inst}: {instructor_loads[inst]} courses")

if __name__ == "__main__":
    generate_courses()