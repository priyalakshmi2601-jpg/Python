sentence = input("Enter the Instrument name : ")
def duplicate_letter(sentence):
    words = sentence.split()
    for i in words :
        only_small = ''.join(char.lower()for char in i if char.isalpha())
    if len (only_small) != len(set(only_small)):
        return True
    return False
if duplicate_letter(sentence):
    print("True")
else :
    print("False")
