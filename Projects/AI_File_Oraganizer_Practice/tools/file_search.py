from pathlib import Path


# def search_folder_org(folder_name:str,search_path:str):
    
#     base_path = Path(folder_name)

#     if not base_path.exists():
#         return f"Folder does not exists "
    
#     return f"Folder exists"
    



# data = search_folder_org(r"D:\Maulali Learning\Python\ZTH\test",r"D:\Maulali Learning\Python\ZTH")
# print(data)

from langchain.tools import tool

@tool
def search_folders(folder_name: str, search_path: str):
    
    """
    Search for folders by name inside the given directory.
    Returns matching folder paths.
    """

    base_path = Path(search_path)

    if not base_path.exists():
        return f"Path does not exist: {search_path}"

    if not base_path.is_dir():
        return f"Not a directory: {search_path}"

    matched_folders = []

    for folder in base_path.rglob("*"):

        if folder.is_dir() and folder_name.lower() in folder.name.lower():

            matched_folders.append(str(folder))

    if not matched_folders:
        return f"No folders found matching '{folder_name}'."

    return matched_folders