# Program for Insertion Sort
A = [17, 7, 10, 26, 14, 29, 18, 1, 9, 20, 12, 21, 15, 23, 30, 4, 27, 19, 11, 6, 2, 16, 5, 3, 13, 24, 8, 25, 2, 22, 28]
# Traverse through the array
for i in range(1, len(A)):

    value = A[i]

    # Move elements of A[0..i-1], that are
    # greater than value, to one position ahead
    # of their current position
    j = i -1
    while j >= 0 and value < A[j]:
        A[j + 1] = A[j]
        j -= 1
        A[j + 1] = value

# Driver code

print ("Sorted array")
for i in range(len(A)):
    print("%d" %A[i],end=" ")