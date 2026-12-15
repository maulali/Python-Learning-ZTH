from pathlib import Path 
from langchain.tools import tool





@tool
def folder_path(folder_name:str,search_path:str):
    """This is folder search exists in given path so give only answer into system """
    path = Path(search_path)
    
    if not path.exists():
        return f"Not exists folder path"

    if not path.is_dir():
        return f"Not exists dir"
    
    return f"exists"    
    

# search_path = Path("D:\Maulali Learning\Python\ZTH\Projects\AI_File_Oraganizer")
# print(search_path.is_dir())