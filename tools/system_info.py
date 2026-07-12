import platform
import socket
import sys

import psutil



def get_ip_address():

    try:

        hostname = socket.gethostname()

        addresses = socket.gethostbyname_ex(
            hostname
        )[2]


        for address in addresses:

            if not address.startswith("127."):

                return address


    except Exception:

        pass


    return "Unavailable"





def show_system_info():


    memory = psutil.virtual_memory()


    cpu = psutil.cpu_percent(
        interval=1
    )


    info = f"""
~/ihateyoualltime System Info


Operating System:
{platform.system()} {platform.release()}


Machine:
{platform.machine()}


Processor:
{platform.processor()}


CPU Usage:
{cpu}%


RAM Total:
{round(memory.total / (1024 ** 3), 2)} GB


RAM Used:
{round(memory.used / (1024 ** 3), 2)} GB


RAM Usage:
{memory.percent}%


Python Version:
{sys.version.split()[0]}


IP Address:
{get_ip_address()}
"""


    return info.strip()