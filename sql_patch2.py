with open('/tmp/repo/SQLiDumper.exe', 'rb') as f:
    data = bytearray(f.read())

import struct

old_vb_token = bytes.fromhex('B0 3F 5F 7F 11 D5 0A 3A'.replace(' ', ''))
new_vb_token = bytes.fromhex('b0 3f 5f 7f 11 d5 0a 3a'.replace(' ', ''))
# Actually Microsoft.VisualBasic version is the issue. It says "Version=10.0.0.0". Wait, let's see what version we have.
