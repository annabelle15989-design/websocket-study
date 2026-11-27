import asyncio
from websockets.asyncio.server import serve

async def echo(websocket):               #这里是因为我们的库是基于 asyncio 异步 IO，所以这里要写async
    async for message in websocket:      #通过for循环等待客户端发送的消息
        await websocket.send(message)
        print("收到:", message)

async def main():
    async with serve(echo, "localhost", 8777):  #创建websocket服务器
        await asyncio.Future() #echo 为客户端接入时执行的回调，[localhost](https://localhost)限制仅本机访问，8765 是监听端口
                             #future是异步占位对象
if __name__ == "__main__":
    asyncio.run(main())
