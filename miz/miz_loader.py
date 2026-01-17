import zipfile
from lupa import LuaRuntime

lua = LuaRuntime(unpack_returned_tuples=True)

def load_mission(miz_path):
    with zipfile.ZipFile(miz_path, "r") as z:
        mission = z.read("mission").decode("utf-8")
    return lua.execute(mission)
