import sys

if len(sys.argv) == 3:
    total_classes = int(sys.argv[1])
    attended_classes = int(sys.argv[2])
else:
    total_classes = 100
    attended_classes = 75

if total_classes == 0:
    attendance_percentage = 0
else:
    attendance_percentage = (attended_classes / total_classes) * 100

print("Total Classes Held:",total_classes)
print("Classes Attended:",attended_classes)
print("Attendance Percentage:",round(attendance_percentage, 2),"%")
