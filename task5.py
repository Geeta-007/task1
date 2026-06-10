open("task5.txt","w").write("")
for i in range(1,5):
    txt ="*" * i
    print(txt)
    open("task5.txt","a").write(txt + "\n")