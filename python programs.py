#Reverse a given string without using built-in reverse functions
s=input("Enter a string: ")
reversed_str=""
for char in s:
    reversed_str=char+reversed_str
print("Reversed string:",reversed_str)

#count the frequency of each character in a string
a=input("Enter a string: ")
freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1
for key,value in freq.items():
    print(f"'{key}':{value}")


#check if a string is a palindrome
a=input("Enter a string: ")
b=a[::-1]
if a==b:
	print("palindrome")
else:
	print("not palindrome")



#Remove all spaces from a given string
s=input("Enter a string: ")
no_spaces=s.replace(" ", "")
print("print string without spaces:",no_spaces)

	







#count the number of vowels and consonants in a string
a=input("Enter a string: ")
vowels="aeiouAEIOU"
vowel_count=0
consonant_count=0
for ch in a:
	if ch.isalpha():
		if ch in vowels:
			vowel_count+=1
		else:
			constant_count+=1
print("vowels:",vowel_count)
print("consonants:",consonant_count)






