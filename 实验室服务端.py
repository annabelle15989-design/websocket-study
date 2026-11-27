import asyncio
from websockets.asyncio.server import serve
from websockets.datastructures import Headers
from websockets.http11 import Response

PAGE = """
<!DOCTYPE html>
<html>
<body>
<input id="inp">
<button onclick="send()">发送</button>
<div id="box"></div>
<script>
const ws = new WebSocket("ws://" + location.host);
ws.onmessage = e => box.append("收到："+e.data+"\\n");
function send(){
    ws.send(inp.value);
    box.append("发出："+inp.value+"\\n");
    inp.value = "";
}
</script>
</body>
</html>
"""

async def echo(websocket):
    async for message in websocket:
        print("收到:", message, flush=True)
        await websocket.send(message)

def process_request(connection, request):
    if request.headers.get("Upgrade", "").lower() == "websocket":
        return None
    if request.path != "/":
        return connection.respond(404, "Not Found\n")
    body = PAGE.encode("utf-8")
    headers = Headers()
    headers["Content-Type"] = "text/html; charset=utf-8"
    headers["Content-Length"] = str(len(body))
    return Response(200, "OK", headers, body)

async def main():
    async with serve(echo, "0.0.0.0", 8899, process_request=process_request):
        print("已启动: http://localhost:8899", flush=True)
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())

#每次运行步骤如下：
#cd /d D:\1.大三上学期\websocket
#python 实验室服务端.py