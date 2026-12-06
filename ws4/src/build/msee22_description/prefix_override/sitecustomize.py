import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/stefano/ece569-fall2026/Lab4/ws4/src/install/msee22_description'
