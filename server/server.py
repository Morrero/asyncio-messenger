import asyncio

clients = []

async def handle_client(reader, writer):
    addr = writer.get_extra_info('peername')
    print(f"The client has connected: {addr}")
    clients.append(writer)

    while True:
        data = await reader.readline()
        if not data:
            print(f"The client has disconnected: {addr}")
            writer.close()
            await writer.wait_closed()
            break

        message = data.decode().strip()
        print(f"The message received: {message}")

        for client in clients:
            if client != writer:
                client.write(f"{addr}: {message}\n".encode())
                await client.drain()


async def main():
    server = await asyncio.start_server(handle_client, host="127.0.0.1", port=8080)
    print("The server is running on port 8080")
    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())