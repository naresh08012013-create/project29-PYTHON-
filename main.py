class reverse:
    def __init__(self, s):
        self.s = s

    def reverse_string(self):
        return self.s[::-1]
s = ""
input_string = str(input("Enter a word: "))
r = reverse(input_string)
print(r.reverse_string())