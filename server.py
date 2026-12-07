import socket
import select
import struct
import sys
import random

FMT = 'ci'
SIZE = struct.calcsize(FMT)


def reply(conn, char):
    conn.sendall(struct.pack(FMT, char, 0))


def main():
    host = sys.argv[1]
    port = int(sys.argv[2])

    number = random.randint(1, 100)
    game_over = False
    print('The number is', number)

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen()

    inputs = [server]
    buffers = {} 

    try:
        while True:
            readable, _, _ = select.select(inputs, [], [], 1.0)

            for s in readable:
                if s is server:
                    conn, addr = server.accept()
                    inputs.append(conn)
                    buffers[conn] = b''
                    continue

                try:
                    data = s.recv(1024)
                except OSError:
                    data = b''

                if not data:
                    inputs.remove(s)
                    del buffers[s]
                    s.close()
                    continue

                buffers[s] += data
                while len(buffers[s]) >= SIZE:
                    msg = buffers[s][:SIZE]
                    buffers[s] = buffers[s][SIZE:]
                    op, value = struct.unpack(FMT, msg)

                    if game_over:
                        answer = b'V'
                    elif op == b'<':
                        answer = b'I' if number < value else b'N'
                    elif op == b'>':
                        answer = b'I' if number > value else b'N'
                    elif op == b'=':
                        if number == value:
                            answer = b'Y'
                            game_over = True
                        else:
                            answer = b'K'
                    else:
                        answer = b'K'

                    reply(s, answer)
    except KeyboardInterrupt:
        pass
    finally:
        for s in inputs:
            s.close()


if __name__ == '__main__':
    main()