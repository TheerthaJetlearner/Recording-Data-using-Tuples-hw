groups = []
for i in range(5):
    print("\n Enter your group details")

    name = input("Group Name: ")
    size = int(input("Size of the Group: "))
    date = input("Date of the Competition (YYYY-MM-DD): ")
    venue = input("Venue: ")
    medal = input("Type of Medal (Gold/Silver/Bronze): ")  

    group = (name,size,date,venue,medal)
    groups.append(group)

print("\nGroup Records:")
for g in groups:
    print(g)

