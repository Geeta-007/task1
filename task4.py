n = int(input("enter rows:"))
open("task4.txt","w").write("")

for i in range(n):
    txt="####"
    print(txt)
    open("task4.txt","a").write(txt + "\n")