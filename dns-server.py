import socket
import struct

class DNSServer:
    def __init__(self, host='0.0.0.0', port=53):
        self.host = host
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def start(self):
        """Start the DNS server"""
        self.sock.bind((self.host, self.port))
        print(f"DNS Server started on {self.host}:{self.port}")

        while True:
            try:
                data, addr = self.sock.recvfrom(512)
                print(f"\nReceived query from {addr}")
                print(f"Raw data: {data.hex()}")

                
                response = self.build_simple_response(data)
                self.sock.sendto(response, addr)

            except Exception as e:
                print(f"Error: {e}")

    def build_simple_response(self, query):
        """Build a simple DNS response"""
        
        transaction_id = query[:2]

        
        flags = b'\x81\x80'


        qdcount = b'\x00\x01'
        ancount = b'\x00\x01'
        nscount = b'\x00\x00'
        arcount = b'\x00\x00'


        question = query[12:]  


        answer = (
            b'\xc0\x0c'
            b'\x00\x01'
            b'\x00\x01'  
            b'\x00\x00\x00\x3c' 
            b'\x00\x04'  
            b'\x7f\x00\x00\x01'  
        )

        return transaction_id + flags + qdcount + ancount + nscount + arcount + question + answer

if __name__ == '__main__':
    server = DNSServer()
    try:
        server.start()
    except KeyboardInterrupt:

        print("\nShutting down server...")
