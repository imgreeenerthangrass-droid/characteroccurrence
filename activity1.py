word = input("Enter a word: ")
char = input("Enter your own letter: ")

count = 0
i = 0

while(i <len(word)):
    if(word[i] == char):
        count = count + 1
    i = i + 1

print("The amount of times that the letter", char, "has occured:", count)