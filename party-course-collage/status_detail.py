# -*- coding: utf-8 -*-
import os, sys
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from anki.sync_pb2 import SyncAuth
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
auth = SyncAuth(hkey=r"LBc(>o-OudE:}xt`", endpoint="https://sync35.ankiweb.net/")
st = col.sync_status(auth)
print(st)
print([f for f in st.ListFields()])
sys.stdout.flush(); col.close(); os._exit(0)
