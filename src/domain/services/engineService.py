from ctypes import Array
import socket
import time
from legacy.tsMetadata import State
from sfix.client import dictionary as d
from sfix.client.client import *


def stop_server() -> None:
    ##region
    """
    Ask the trading server to stop:
    """
    buffer = sfix_createBuffer(0)
    message = sfix_compose(buffer, "E", Array())
    try:
        response = send(message, exit=True)
        __handle_error(response)
    except:
        return
    ##endregion


def reset_state() -> None:
    ##region
    """
    Ask the trading server to reset statistics
    """
    SFIX_Pair_Array = SFIX_Pair * 0
    empty = SFIX_Pair_Array()
    buffer = sfix_createBuffer(0)
    message = sfix_compose(buffer, "R", empty)
    try:
        response = send(message)
        __handle_error(response)
    except:
        return
    ##endregion


def change_strategy(name: str) -> None:
    ##region
    """
    Ask the trading server to change strategy
    :param name: The choosen strategy name
    """
    message = sfix_strategy(name)
    try:
        response = send(message)
        __handle_error(response)
    except:
        return
    ##endregion


def get_state() -> State | None:
    ##region
    """
    Ask the trading server for statistics
    """
    SFIX_Pair_Array = SFIX_Pair * 0
    empty = SFIX_Pair_Array()
    buffer = sfix_createBuffer(0)
    message = sfix_compose(buffer, "S", empty)
    try:
        res = send(message)
        __handle_error(res)
        return State.from_fix(res)
    except:
        return
    ##endregion


def send(message: str, exit=False) -> str:
    ##region
    """
    Send a SFIX message to the trading server
    :param message: The message
    :param exit: Whenever to stop the server
    """
    out = ""
    retries = 10  # Increase the number of retries
    address = ("127.0.0.1", 8080)

    if not __is_valid_address(address):
        raise Exception("Invalid address.")

    while retries > 0:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
                client_socket.connect(address)
                client_socket.sendall(message.encode())
                if exit:
                    break
                data = client_socket.recv(256)
                out = data.decode()
                break  # exit the retry loop if connection is successful
        except (ConnectionRefusedError, OSError) as e:
            if isinstance(e, OSError):
                print(f"OSError: {e.strerror} (errno {e.errno})")
                if e.errno == 49:
                    print("Can't assign requested address. Retrying...")
            else:
                print("ConnectionRefusedError. Retrying...")
            time.sleep(2 ** (10 - retries))  # exponential backoff
            retries -= 1
    if retries == 0:
        raise Exception("Failed to connect to the server after multiple attempts.")
    return out
    ##endregion


def __is_valid_address(address: tuple[str, int]) -> bool:
    ##region
    """
    Check if the provided ip address/port pair are valid
    :param address: ip address, port number
    """
    ip, port = address
    if not (0 <= port <= 65535):
        return False
    try:
        socket.inet_aton(ip)
        return True
    except socket.error:
        return False
    ##endregion


def __handle_error(response: str) -> None:
    ##region
    """
    Raise an error on sfix error message type
    :param response: sfix message
    """
    array = sfix_parse(response)
    index = int(d.Tag.MESSAGE_TYPE.value)
    k: SFIX_KeyValue = array[index]
    match k.value.decode("utf-8"):
        case "E":
            value: SFIX_KeyValue = array[int(d.Tag.DESCRIPTION.value)]
            msg = f"Error: '{value.value.decode("utf-8")}'"
            raise Exception(msg)
        case _:
            return
    ##endregion
