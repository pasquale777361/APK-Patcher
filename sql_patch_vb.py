with open('/tmp/repo/SQLiDumper.exe', 'rb') as f:
    data = bytearray(f.read())

import struct

# The issue is that Microsoft.VisualBasic version is 10.0.0.0 in the reference, but the one we have might be different or something else. Let's see what version Microsoft.VisualBasic has.
