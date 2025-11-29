import asyncio
import aioconsole

async def tcp_client():
    reader, writer = await asyncio.open_connection("127.0.0.1", 8080)

    async def send():
        while True:
            msg = await aioconsole.ainput("Enter a message: ")
            writer.write(f"{msg}\n".encode())
            await writer.drain()

    async def receive():
        while True:
            data = await reader.readline()
            if not data:
                print("Connection closed")
                break
            print("\nReceived:", data.decode().strip())
            print("Enter a message: ", end="", flush=True)

    await asyncio.gather(send(), receive())

asyncio.run(tcp_client())
