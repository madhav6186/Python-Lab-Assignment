coding = set(input("Enter Coding Club members: ").split())
robotics = set(input("Enter Robotics Club members: ").split())

print("Coding Club:", coding)
print("Robotics Club:", robotics)

coding.add(input("Enter new member: "))
robotics.discard(input("Enter member to remove: "))

print("Union:", coding | robotics)
print("Intersection:", coding & robotics)
print("Difference:", coding - robotics)
print("Symmetric difference:", coding ^ robotics)

name = input("Enter student name: ")

if name in coding and name in robotics:
    print("Member of both clubs")
elif name in coding:
    print("Coding Club only")
elif name in robotics:
    print("Robotics Club only")
else:
    print("Not a member")

print("Coding Club members:", len(coding))
print("Robotics Club members:", len(robotics))
