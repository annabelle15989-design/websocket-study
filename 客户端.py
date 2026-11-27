import asyncio
from websockets.asyncio.client import connect

async def main():             #定义一个main函数
    async with connect("ws://localhost:8777") as ws:    #connect建立一个连接，连接到localhost:8765
                                                        #with是异步上下文管理器，这样等整个程序结束之后不需要close（）
        await ws.send("你好")
        reply = await ws.recv()                         #阻塞等待接收服务端发回来的消息，异步 IO 操作
        print("服务端说:", reply)

asyncio.run(main())
