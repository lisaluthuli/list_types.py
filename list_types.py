# Pseudocode:

#Store the names of three friends in a list called 'friends_names'
#Names of the friends are: Dom, SK, and Tommy
#Write statements to print the name of the first friend then the last friend from the list and the length of the list.
#Define a list called friends_ages that contains the ages of the three friends in a corresponding manner
#The ages of the friends are: 25, 30, and 28
#Print each friends name and the corresponding age in a sentence format.

#Python Code:

# Store the names of three friends in a list called 'friends_names'
friends_names = ["Dom", "SK", "Tommy"]

# Print the name of the first friend
print("The first friend is:", friends_names[0])
# Output: The first friend is: Dom

# Print the name of the last friend
print("The last friend is:", friends_names[-1])
# Output: The last friend is: Tommy

# Print the length of the list
print("The number of friends is:", len(friends_names))
# Output: The number of friends is: 3

# Define a list called friends_ages that contains the ages of the three friends
friends_ages = [25, 30, 28]

# Print each friend's name and corresponding age
for i in range(len(friends_names)):
    print(f"{friends_names[i]} is {friends_ages[i]} years old.")
# Output:
# Dom is 25 years old.
# SK is 30 years old.
# Tommy is 28 years old.    


