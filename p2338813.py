file = open ("devices" , "r")

for line in file:
    line = line.strip()
    print(line)
file.close()