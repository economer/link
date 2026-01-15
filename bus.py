"""
Bus class definition
"""

class Bus:
    """Represents a school bus with its properties and assigned students"""

    def __init__(self, bus_id, name, capacity, depot_lat, depot_lon,
                 role="primary", active=True, bus_type="Standard"):
        self.bus_id = bus_id
        self.name = name
        self.capacity = capacity
        self.depot = (depot_lat, depot_lon)
        self.role = role  # "primary", "feeder", "shuttle"
        self.active = active
        self.bus_type = bus_type
        self.students = []
        self.stops = []
        self.route = None  # Calculated route
        self.constraints = {}
        self.config = {
            'n_stops': 6,
            'clustering_method': 'kmeans'
        }

    def assign_student(self, student):
        """Assign a student to this bus"""
        if len(self.students) < self.capacity:
            self.students.append(student)
            student.assigned_bus = self
            return True
        return False

    def remove_student(self, student):
        """Remove a student from this bus"""
        if student in self.students:
            self.students.remove(student)
            student.assigned_bus = None
            return True
        return False

    def get_student_count(self):
        """Get number of students assigned to this bus"""
        return len(self.students)

    def is_full(self):
        """Check if bus is at capacity"""
        return len(self.students) >= self.capacity

    def get_utilization(self):
        """Get bus utilization as a percentage"""
        if self.capacity == 0:
            return 0
        return (len(self.students) / self.capacity) * 100

    def to_dict(self):
        """Convert bus to dictionary for serialization"""
        return {
            'bus_id': self.bus_id,
            'name': self.name,
            'capacity': self.capacity,
            'depot': self.depot,
            'role': self.role,
            'active': self.active,
            'bus_type': self.bus_type,
            'config': self.config,
            'constraints': self.constraints,
            'student_ids': [s.student_id for s in self.students]
        }

    @classmethod
    def from_dict(cls, data):
        """Create bus from dictionary"""
        bus = cls(
            bus_id=data['bus_id'],
            name=data['name'],
            capacity=data['capacity'],
            depot_lat=data['depot'][0],
            depot_lon=data['depot'][1],
            role=data.get('role', 'primary'),
            active=data.get('active', True),
            bus_type=data.get('bus_type', 'Standard')
        )
        bus.config = data.get('config', bus.config)
        bus.constraints = data.get('constraints', {})
        return bus

    def __repr__(self):
        return f"Bus({self.bus_id}, {self.name}, {len(self.students)}/{self.capacity} students)"
