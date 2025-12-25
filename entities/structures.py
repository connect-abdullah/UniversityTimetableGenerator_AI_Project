class Course:
    def __init__(self, code, name, instructor, size, is_lab, program, semester):
        self.code = code
        self.name = name
        self.instructor = instructor
        self.size = size
        self.is_lab = is_lab
        self.program = program      
        self.semester = semester    
        self.slots_needed = 2 if is_lab else 1
        
    # just for debugging (delete later)
    def __repr__(self): 
        return f"{self.program}-{self.semester} {self.name}"

class Room:
    def __init__(self, name, capacity, is_lab):
        self.name = name
        self.capacity = capacity
        self.is_lab = is_lab

class TimeSlot:
    def __init__(self, day, start_time, index):
        self.day = day
        self.start_time = start_time
        self.id = index 
    
    def __repr__(self): return f"{self.day} {self.start_time}"
