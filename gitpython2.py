# Function to reverse a list using a loop
def revlst(lst):
    revlst = []
    for i in range(len(lst) - 1, -1, -1):
        revlst.append(lst[i])
    return revlst

nos = [110, 220, 330, 440, 550]
revnos = revlst(nos)
print("Original list:", nos)
print("Reversed list:", revnos)