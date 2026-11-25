# -*- coding: utf-8 -*-
import re, sys, os
def extract(p):
    b = open(p,'rb').read()
    # try utf-16le decode of whole file
    t = b.decode('utf-16le', errors='ignore')
    # keep CJK, ascii printable, common punctuation
    def ok(ch):
        o = ord(ch)
        return (0x4e00 <= o <= 0x9fff) or (0x3000 <= o <= 0x303f) or (0xff00 <= o <= 0xffef) or (32 <= o < 127) or ch in '\r\n\t'
    out = []
    for ch in t:
        out.append(ch if ok(ch) else '\n')
    s = ''.join(out)
    s = re.sub(r'\n{2,}', '\n', s)
    s = re.sub(r'[ \t]{2,}', ' ', s)
    return s
if __name__ == '__main__':
    p = sys.argv[1]
    s = extract(p)
    sys.stdout.buffer.write(s.encode('utf-8'))
