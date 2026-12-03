#!/usr/bin/env python3
import sys

def rotate_left(n, d):
    return ((n << d) | (n >> (32 - d))) & 0xFFFFFFFF

def generate_serial(name):
    name_bytes = name.encode('utf-8')
    if not (4 <= len(name_bytes) <= 32):
        return None
    
    L = len(name_bytes)
    S = 0x811c9dc5
    val = 0
    for b in name_bytes:
        val = (b ^ S) & 0xFFFFFFFF
        val = (val * 0x1000193) & 0xFFFFFFFF
        val = rotate_left(val, 7)
        S = val ^ 0xA5A5A5A5
    
    v2 = val ^ 0x7b081b4a
    v3 = ((S >> 11) ^ (L * 0x1337)) & 0xFFFF
    return f"{v2:08X}-{v3:04X}"

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <name>")
        sys.exit(1)
    
    serial = generate_serial(sys.argv[1])
    if serial:
        print(serial)
    else:
        print("Name must be 4-32 characters.")
        sys.exit(1)
