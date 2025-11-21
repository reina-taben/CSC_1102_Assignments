# Guest List
guests = ['John', 'Emily', 'Michael']

# Invite guests to dinner
for guest in guests:
    print("Hey " + guest + ", you're invited to dinner!")

# Michael can't make it, replace with Sarah
print("Sorry, Michael can't make it.")
guests[2] = 'Sarah'

# Re-invite guests to dinner
for guest in guests:
    print("Hey " + guest + ", you're invited to dinner!")

# Found a bigger dinner table, add more guests
print("Good news, I found a bigger dinner table!")
guests.insert(0, 'David')
guests.insert(2, 'Jessica')
guests.append('Kevin')

# Invite all guests to dinner
for guest in guests:
    print("Hey " + guest + ", you're invited to dinner!")

# Can only invite two people for dinner
print("Sorry, I can only invite two people for dinner.")

# Remove guests until only two remain
while len(guests) > 2:
    guest = guests.pop()
    print("Sorry " + guest + ", I can't invite you to dinner.")

# Invite remaining two guests
for guest in guests:
    print("Hey " + guest + ", you're still invited to dinner!")

# Remove last two guests
del guests[0]
del guests[0]
print(guests)  # Should be an empty list
