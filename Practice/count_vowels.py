text = 'I am a student of uniglobe college '

vowels = ['a','e','i','o','u']
vowels_count = 0
vowel_count = {

}

for s in text :
     if(s.lower() in vowels):
        if(s.lower() in vowel_count):
            vowel_count[s] += 1
        else :
            vowel_count[s] = 1
            

for vow in vowel_count:
    print(vow , vowel_count[vow])