# EX01 Developing a Simple Webserver
## Date:8-12-2026

## AIM:
To develop a simple webserver to serve html pages and display the Device Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
# EXPERIMENT 1 – DEVELOPING A SIMPLE WEBSERVER

## AIM

To develop a simple webserver using Python to serve HTML pages and display the device specifications of a laptop.

## DESIGN STEPS

**Step 1:** HTML content creation.

**Step 2:** Design of webserver workflow.

**Step 3:** Implementation using Python code.

## PROGRAM

### Python Code – web.py

```python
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
```

## OUTPUT:
<img width="1920" height="1080" alt="Screenshot (352)" src="https://github.com/user-attachments/assets/651c5275-3a02-4f27-b3ff-dcf0dc563c8d" />



## RESULT:

Thus, a simple webserver was successfully developed using Python to display laptop device specifications in an HTML table.


