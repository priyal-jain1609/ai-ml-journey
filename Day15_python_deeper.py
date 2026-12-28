#  use hue functions/methods, small meaning:

# 1. list() — list banana
# 2. dict.fromkeys() — duplicate hatana, order same rakhna
# 3. set() — duplicate hatana
# 4. sorted() — order me lagana
# 5. strip() — aage-peeche extra space hatana
# 6. lower() — small letters karna
# 7. replace() — ek cheez ko dusri se badalna
# 8. split() — text ko words ki list banana
# 9. get() — dictionary me value lena, na mile to default
# 10. max() — sabse bada dhundhna
# 11. items() — dictionary ke name-value pairs lena
# 12. lambda — chhota one-line function
# 13. print() — output dikhana

# Do jagah use hua hai:

# *1. count.get(word, 0)*
# count dictionary me word ka purana count lao.
# - Word pehle aa chuka hai → purana count milega
# - Word pehli baar hai → error ki jagah 0 milega

# Phir +1 karke naya count save.

# Example pehli baar ml: 0 + 1 = 1
# Dusri baar ml: 1 + 1 = 2

# *2. key=count.get*
# Yahan brackets nahi hain. Matlab max ko bola: har word ka count count.get se nikaal kar compare karo.

# One line: *get dictionary se value safely laata hai, key na mile to default deta hai.*



skills = ["python", "sql", "python", "ml", "sql", "pandas"]

unique_skills = list(dict.fromkeys(skills))
print(unique_skills)

sorted_skills = sorted(set(skills))
print(sorted_skills)

text = "  Priyal Jain, AI ML Engineer  "
clean_words = text.strip().lower().replace(",", "").split()
print(clean_words)

words = ["ml", "python", "ml", "sql", "python", "ml"]

count = {}
for word in words:
    count[word] = count.get(word, 0) + 1

print(count)
print(max(count, key=count.get))


scores = {"Asha": 80, "Rahul": 65, "Meera": 92}
sorted_scores = sorted(scores.items(), key=lambda item: item[1], reverse=True)
print(sorted_scores)