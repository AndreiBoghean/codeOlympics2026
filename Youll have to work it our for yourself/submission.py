inp = input()
end = len(inp)
i = 0

exec('inp = "' + inp + '"')
print("".join([chr(ord(c)+len(inp)) for c in inp]))

exit()
specialCount = inp.count("\\x")
effectiveLen = len(inp) - 2*specialCount
print(f"{effectiveLen=}")

newinp = ""
while i < end:
    sub = inp[i:i+3]
    if sub[0:2] != "\\x":
        convertedChar = chr(ord(sub[0]) + effectiveLen)
        newinp += convertedChar
    else:
        multip = 16*int(sub[2])
        newChar = chr(ord(' ') + 16*multip)
        newinp += newChar
        i += 2
    i += 1
    
print("result:", newinp)
print("".join([chr(ord(c)+18) for c in inp]))
# print("".join([chr(ord(c)+len(inp)) for c in inp]))
