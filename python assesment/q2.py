s = input("Enter a Sentense:").lower()
vowels = "aeiou"
v_count = {}
c_count = {}
for ch in s:
    if ch.isalpha():
        if ch in vowels:
            v_count[ch]=v_count.get(ch,0)+1
        else:
            c_count[ch] = c_count.get(ch,0)+1
tv = sum(v_count.values())
tc = sum(c_count.values())

print("Total Vowels = ",tv)
print("Total Consonants = ",tc)

if tv>0:
    mv = max(v_count,key = v_count.get)
    print("Most frequent vowel=",mv)
else:
    print("no vowels found")
if tc>0:
    lc = min(c_count,key = c_count.get)
    print("Least Frequent consonant=",lc)
else:
    print("no consonants found")
if tc>0:
    print("vowel/Consonant Ratio=",round(tv/tc,2))
else:
    print("Ratio cannot be calculated")
