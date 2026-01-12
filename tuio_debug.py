from pythonosc.dispatcher import Dispatcher
from pythonosc.osc_server import BlockingOSCUDPServer

def dump(addr, *args):
    print(addr, args)

dispatcher = Dispatcher()
dispatcher.map("/*", dump)

# IMPORTANT: listen on ALL interfaces
server = BlockingOSCUDPServer(("0.0.0.0", 3333), dispatcher)
print("Listening on UDP 3333 (0.0.0.0). Move a fiducial in reacTIVision...")
server.serve_forever()
