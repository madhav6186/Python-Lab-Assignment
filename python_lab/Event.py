names = []

for i in range(5):
    names.append(input("Enter event name: "))

events = tuple(names)

print("Registered events:", events)
print("First event:", events[0])
print("Last event:", events[-1])
print("First three events:", events[:3])
print("Total events:", len(events))

search = input("Enter event to search: ")

if search in events:
    print("Event available")
    print("Position:", events.index(search))
else:
    print("Event not available")

print("Count:", events.count(search))

names = list(events)
names.append(input("Enter new event: "))

print("Updated list:", names)

events = tuple(names)
print("Final events:", events)
