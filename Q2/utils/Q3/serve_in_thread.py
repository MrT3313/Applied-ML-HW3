import socket
import time
from threading import Thread


def serve_in_thread(*, server, port: int, host: str = '127.0.0.1') -> str:
	"""Serve an MCP server over HTTP, only to this computer, and return its URL. It stops with the kernel.

	It has its own thread, so the notebook's event loop, and the kernel's interrupt button, are left alone.
	"""
	with socket.socket() as probe:
		if probe.connect_ex((host, port)) == 0:
			raise RuntimeError(f'port {port} is in use: restart the kernel, or choose another port')

	thread = Thread(target=server.run, args=('streamable-http',), kwargs={'host': host, 'port': port}, daemon=True)
	thread.start()
	for _ in range(100):
		with socket.socket() as probe:
			if probe.connect_ex((host, port)) == 0:
				return f'http://{host}:{port}/mcp'
		time.sleep(0.1)
	raise RuntimeError('the server did not start')
