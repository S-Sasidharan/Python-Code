# Creating String
single_Quoted_string = 'Single Quote'
double_Quoted_string = "Double Quote"
multiple_line_string = """This Quote
is a Multiline String."""

print(single_Quoted_string)
print(double_Quoted_string)
print(multiple_line_string)

#String Concatenation
combined = single_Quoted_string + " " + double_Quoted_string
print(combined)

#String Repetition
repeat = single_Quoted_string * 2
print(repeat)

# Indexing and slicing
text = "Python Strings"
print("Original Text:", text)
print("First Character", text[0])
print("Last Character", text[-1])
print("Slice (0:6)", text[0:6])
print("Slice (7:)", text[7:])