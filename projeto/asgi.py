async def app(scope, receive, send):
    # Check if this is an HTTP request
    if scope['type'] == 'http':
        # Send headers
        await send({
            'type': 'http.response.start',
            'status': 200,
            'headers': [
                [b'content-type', b'text/plain'],
            ],
        })
        # Send body
        await send({
            'type': 'http.response.body',
            'body': b'Hello from a new ASGI file!',
        })
    