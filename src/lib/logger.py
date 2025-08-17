import ctypes
import os
from ctypes import c_int, c_char_p, c_void_p, Structure

# Load the shared library
lib_path = os.path.abspath("/Users/sebastientraber/Documents/test/cInPython/bin/liblogger.so")
lib = ctypes.CDLL(lib_path)

# Define the LOG_RuntimeLogger_mode enum
LOG_RuntimeLogger_mode = c_int
LOG_RuntimeLogger_mode_default = 0
LOG_RuntimeLogger_mode_silent = 1

# Define the LOG_RuntimeLogger_code enum
LOG_RuntimeLogger_code = c_int
LOG_RuntimeLogger_code_null = 0
LOG_RuntimeLogger_code_error = 1
LOG_RuntimeLogger_code_success = 2
LOG_RuntimeLogger_code_warning = 3
LOG_RuntimeLogger_code_info = 4

# Define the LOG_Log struct
class LOG_Log(Structure):
    _fields_ = [
        ("timestamp", ctypes.c_long),
        ("code", c_int),
        ("message", c_char_p),
        ("file", c_char_p),
        ("line", c_int)
    ]

# Define the functions from the shared library
lib.LOG_runtimeLogger_log.argtypes = [c_char_p, LOG_RuntimeLogger_code, c_char_p, c_int]
lib.LOG_runtimeLogger_log.restype = c_int

lib.LOG_runtimeLogger_reset.argtypes = []
lib.LOG_runtimeLogger_reset.restype = None

lib.LOG_runtimeLogger_get_last_log.argtypes = []
lib.LOG_runtimeLogger_get_last_log.restype = LOG_Log

# Python functions to interact with the C library
def log_message(message, code, file, line):
    return lib.LOG_runtimeLogger_log(message.encode('utf-8'), code, file.encode('utf-8'), line)

def reset_logger():
    lib.LOG_runtimeLogger_reset()

def get_last_log():
    log = lib.LOG_runtimeLogger_get_last_log()
    return {
        'timestamp': log.timestamp,
        'code': log.code,
        'message': log.message.decode('utf-8') if log.message else None,
        'file': log.file.decode('utf-8') if log.file else None,
        'line': log.line
    }

