#Average----------------------------------------
def avg(L):
    result=0
    for i in L:
        result+=i
    return result/len(L)

L1=[10,20,30,40]
print(avg(L1))

#Maximum without max() using loop------------------------------------------
def find_max(L):
    maxi=L[0]
    for i in range(1,len(L)):
        if L[i]>maxi:
            maxi=L[i]
    return maxi

L2=[3,17,5,17,9]
print(find_max(L2))

#Count Vowel------------------------------------------

def count_vowel(name):
    vowels="aeiouAEIOU"
    count=0
    for i in range(len(name)):   
        if name[i] in vowels:
            count+=1
    return count
text="Priyal Jain"
print(count_vowel(text))

#list comprehension (squares of even number)------------------------

L3=[1,2,3,4,5,6,7,8]
squares=[x**2 for x in L3 if x%2==0]
print(squares)

#word frequency--------------------

def word_count(text):
    words=text.lower().split()
    result={}
    for word in words:
        if word in result:
            result[word]+=1
        else:
            result[word]=1
    return result

text="ml ops ml genai ops"
print(word_count(text))