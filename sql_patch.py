with open('/tmp/repo/SQLiDumper.exe', 'rb') as f:
    data = bytearray(f.read())

import struct

old_token = bytes.fromhex('0F DA 9F 42 3E 1D 98 30'.replace(' ', ''))
new_token = bytes.fromhex('98 3a 1d 97 af b3 2b 71'.replace(' ', ''))

idx = 0
while True:
    idx = data.find(old_token, idx)
    if idx == -1:
        break
    print(f"Found token at {idx}")
    data[idx:idx+8] = new_token
    idx += 8

with open('/tmp/repo/SQLiDumper.exe', 'wb') as f:
    f.write(data)
