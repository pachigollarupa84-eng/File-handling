#File handling - accesing tha data any time we want
#write(), read(), close(),open()
#1.write() - no need to mention print() method
'''a=open("rupa.txt","w")
a.write("codegnan")
a.close()'''

'''a=open("rupa.txt","w")
a.write("data")
a.close()'''

#append()
'''a=open("rupa.txt","a")
a.write("python")
a.close()'''

'''a=open("rupa.txt","a")
a.write("\tpython")
a.close()'''

'''a=open("rupa.txt","a")
a.write("python course")
a.close()'''

#runtime
#1.method
'''a=open("rupa.txt","w")
a.write(input("data"))
a.close()'''

#2.method
'''a=open("rupa.txt","w")
b=input("data")
a.write(b)
a.close()'''

#readlines()
'''a=open("rupa.txt")
print(a.read())   #it will display entire content '''

'''a=open("rupa.txt")
print(a.readline())  #it will display first line '''

'''a=open("rupa.txt")
print(a.readlines())  #it will display with \n '''

'''a=open("rupa.txt")
print(a.read(9)) # length of the characters'''

#writelines - it makes every object side by side
'''a=open("glory.txt","w") #names print without gapes of side by side
b=["mahima","sankeerthana","praharshini","rupa","don"]
a.writelines(b)
a.close()'''

'''a=open("glory.txt","w") #To print the names into new line
b=["mahima","sankeerthana","praharshini","rupa","don"]
a.writelines("\n".join(b))
a.close()'''

#file accesing
'''a=open("funct.py") #selecting a file
print(a.read())'''

'''a=open("C:\\Users\\pachi\\Downloads\\batch 35\\datatypes.py") # selecting with path
print(a.read())'''

'''import os
print(os.path)
print(os.getcwd()) #accesing from another directory of documents
print(os.chdir(r"C:\Users\pachi\OneDrive\Documents"))
print(os.listdir())
b=open("DAYAKAR.docx")
print(b.read())'''

























