with open('/tmp/styler.il', 'r') as f:
    content = f.read()

# Replace the public key
old_key_pattern = '.publickey = (00 24 00 00 04 80 00 00 94 00 00 00 06 02 00 00\n\t\t00 24 00 00 52 53 41 31 00 04 00 00 01 00 01 00\n\t\tB1 20 FF CD DD DB EF 83 AC BA D6 BD E5 AD 73 C2\n\t\tFE A4 E4 F8 DA DE BA 7E CA CD 8A B7 EB 73 F6 D5\n\t\t35 C3 C9 A1 DB A1 50 E8 A2 CD D0 51 EE 4D BE ED\n\t\t9A 56 D9 EA F9 97 1F 77 F0 C3 C0 B3 18 E6 86 52\n\t\t00 B3 B1 EF C6 C4 B7 F1 BD CC CF C9 59 A2 B2 B4\n\t\tF9 BE DD B5 84 B3 9C 09 DC BC E6 95 91 8C CD B9\n\t\t15 36 DE 4C D4 BC 22 CF C1 EA CC E6 09 8A AD C4\n\t\tD5 99 BC 09 B1 CA C2 EE BD FB CB 5B C1 C0 A1 EF )'

with open('/tmp/pub_key.hex', 'r') as f:
    hex_str = f.read().strip()

new_key = '.publickey = ('
for i in range(0, len(hex_str), 48):
    new_key += hex_str[i:i+48] + '\n\t\t'
new_key = new_key.strip()[:-1] + ')'

content = content.replace(old_key_pattern, new_key)

content = content.replace('IL_01a5: ldloc.s 9', 'IL_01a5: br.s IL_01af\n\t\tIL_01a7_dup: nop\n\t\tIL_01a8: nop')
content = content.replace('IL_01ae: throw', 'IL_01ae: nop')
content = content.replace('IL_0143: brtrue.s IL_01af', 'IL_0143: br.s IL_01af')

with open('/tmp/styler_patched.il', 'w') as f:
    f.write(content)
