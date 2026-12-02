import sys

def rol32(n, c):
    return ((n << c) | (n >> (32 - c))) & 0xffffffff

def generate_serial(name):
    name_bytes = name.encode('utf-8')
    s = 0x811c9dc5
    e = 0 # In case of empty name, though 4-32 is expected
    for c in name_bytes:
        e = ((c ^ s) * 0x01000193) & 0xffffffff
        e = rol32(e, 7)
        s = e ^ 0xa5a5a5a5
    
    part1 = e ^ 0x7b081b4a
    part2 = (((len(name_bytes) * 0x1337) & 0xffff) ^ (s >> 11)) & 0xffff
    return "%08X-%04X" % (part1, part2)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)
    print(generate_serial(sys.argv[1]))
