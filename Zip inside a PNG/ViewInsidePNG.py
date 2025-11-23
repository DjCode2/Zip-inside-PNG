import struct

def read_chunks(filename):
    with open(filename, "rb") as f:
        signature = f.read(8)
        print("Signature:", signature.hex())

        while True:
            chunk_header = f.read(8)
            if len(chunk_header) < 8:
                break

            length, chunk_type = struct.unpack(">I4s", chunk_header)
            data = f.read(length)
            crc = f.read(4)

            print(f"Chunk {chunk_type.decode('ascii')} - {length} bytes")

read_chunks("test_with_zip.png")


