import json
import urllib.request


def wsgi_app(environ, start_response):
    path = environ.get("PATH_INFO", "/").lstrip("/")
    if not path:
        status = "400 Bad Request"
        response = {"error": "Currency required"}
    else:
        try:
            url = f"https://api.exchangerate-api.com/v4/latest/{path.upper()}"
            with urllib.request.urlopen(url) as resp:
                response = json.loads(resp.read())
            status = "200 OK"
        except Exception as e:
            status = "500 Internal Server Error"
            response = {"error": str(e)}

    body = json.dumps(response).encode("utf-8")
    headers = [("Content-Type", "application/json")]
    start_response(status, headers)
    return [body]


async def asgi_app(scope, receive, send):
    if scope["type"] != "http":
        return

    path = scope.get("path", "/").lstrip("/")
    if not path:
        status = 400
        response = {"error": "Currency required"}
    else:
        try:
            url = f"https://api.exchangerate-api.com/v4/latest/{path.upper()}"
            with urllib.request.urlopen(url) as resp:
                response = json.loads(resp.read())
            status = 200
        except Exception as e:
            status = 500
            response = {"error": str(e)}

    body = json.dumps(response).encode("utf-8")

    await send(
        {
            "type": "http.response.start",
            "status": status,
            "headers": [(b"content-type", b"application/json")],
        }
    )
    await send(
        {
            "type": "http.response.body",
            "body": body,
        }
    )


if __name__ == "__main__":
    import sys

    mode = sys.argv[1] if len(sys.argv) > 1 else "wsgi"

    if mode == "wsgi":
        from wsgiref.simple_server import make_server

        print("Running WSGI on http://127.0.0.1:8000")
        make_server("127.0.0.1", 8000, wsgi_app).serve_forever()
    elif mode == "asgi":
        import uvicorn

        print("Running ASGI on http://127.0.0.1:8000")
        uvicorn.run("main:asgi_app", host="127.0.0.1", port=8000, reload=True)
