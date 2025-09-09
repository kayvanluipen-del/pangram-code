#counting vowals

inputstring = input("Enter a string:    ")
vowals={
"a":0,
"e":0,
"i":0,
"u":0,
"o":0,
}
for c in inputstring:
    if c in vowals :
        vowals[c] +=1
print(vowals)


#counting number of alphabet

inputtext = input("Enter a text:     ")

charcount = {}

for c in inputtext:
    if c.isalpha():
        if c in charcount:
            charcount[c] +=1
        else:
            charcount[c] =1

print(charcount)

#numeric pangram

inputcount = input("Enter a list of numbers")

numbers={
"1":0,
"2":0,
"3":0,
"4":0,
"5":0,
"6":0,
"7":0,
"8":0,
"9":0,
"0":0,
}

for n in inputcount:
    if n in numbers:
        numbers[n] +=1

pangram = True 
for count in numbers.values():
    if count==0:
        pangram = False

if pangram:
    print("Enterd number is a pangram")
else:
    print("Enterd number is not a pangram")