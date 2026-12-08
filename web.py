
from http.server import HTTPServer, BaseHTTPRequestHandler
import platform
import socket

content = """
<!DOCTYPE html>
<html>
<head>
    <title>Laptop Specifications</title>

    <style>
        body {
            background-color: #0b1120;
            color: white;
            font-family: Arial;
            text-align: center;
            padding: 40px;
        }

        h1 {
            color: #38bdf8;
        }

        table {
            margin: auto;
            width: 70%;
            border-collapse: collapse;
            background-color: #172235;
        }

        th {
            background-color: #075985;
            color: white;
        }

        th, td {
            padding: 15px;
            border: 1px solid #334155;
        }

        tr:nth-child(even) {
            background-color: #1e293b;
        }

        td:last-child {
            color: #38bdf8;
        }
    </style>
</head>

<body>

    <h1>LAPTOP SYSTEM INFORMATION</h1>
    <h3>Device Specifications Report</h3>

    <table>
        <tr>
            <th>S.NO</th>
            <th>Specification</th>
            <th>Details</th>
        </tr>

        <tr>
            <td>1</td>
            <td>Computer Name</td>
            <td>COMPUTER_NAME</td>
        </tr>

        <tr>
            <td>2</td>
            <td>Operating System</td>
            <td>OPERATING_SYSTEM</td>
        </tr>

        <tr>
            <td>3</td>
            <td>Processor</td>
            <td>PROCESSOR</td>
        </tr>

        <tr>
            <td>4</td>
            <td>Architecture</td>
            <td>ARCHITECTURE</td>
        </tr>

        <tr>
            <td>5</td>
            <td>IP Address</td>
            <td>IP_ADDRESS</td>
        </tr>

    </table>

</body>
</html>
"""

content = content.replace("COMPUTER_NAME", socket.gethostname())
content = content.replace("OPERATING_SYSTEM", platform.system())
content = content.replace("PROCESSOR", platform.processor())
content = content.replace("ARCHITECTURE", platform.machine())
content = content.replace("IP_ADDRESS", socket.gethostbyname(socket.gethostname()))


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        print("Request received")

        self.send_response(200)

        self.send_header('Content-type', 'text/html')

        self.end_headers()

        self.wfile.write(content.encode())


server_address = ('127.0.0.1', 8000)

httpd = HTTPServer(server_address, MyHandler)

print("My webserver is running...")

httpd.serve_forever()
