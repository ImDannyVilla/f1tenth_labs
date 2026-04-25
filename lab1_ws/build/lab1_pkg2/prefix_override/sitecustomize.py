import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/imdannyvilla/f1tenth_labs/lab1_ws/install/lab1_pkg2'
