from itertools import islice
from pathlib import Path
from langchain_core.tools import tool
from config import APPROVED_FOLDERS

MAX_RESULTS = 50


def is_path_allowed(path):
    target = Path(path).resolve()
    for folder in APPROVED_FOLDERS:
        if target.is_relative_to(folder.resolve()):
            return True
    return False


def _format(paths, base):
    return [
        {"name": str(p.relative_to(base)), "type": "folder" if p.is_dir() else "file"}
        for p in paths
    ]


@tool
def list_files(folder: str):
    '''List files and subfolders inside an approved folder.'''
    if not is_path_allowed(folder):
        return {"error": "Path not allowed"}
    base = Path(folder)
    if not base.is_dir():
        return {"error": "Folder not found"}

    items = list(base.iterdir())
    return {
        "items": _format(items[:MAX_RESULTS], base),
        "total": len(items),
        "truncated": len(items) > MAX_RESULTS,
    }


@tool
def search_files(folder: str, keyword: str):
    '''Search an approved folder (and its subfolders) by name part or extension like .pdf.'''
    if not is_path_allowed(folder):
        return {"error": "Path not allowed"}
    base = Path(folder)
    if not base.is_dir():
        return {"error": "Folder not found"}

    found = list(islice(base.rglob(f"*{keyword}*"), MAX_RESULTS + 1))
    return {
        "items": _format(found[:MAX_RESULTS], base),
        "truncated": len(found) > MAX_RESULTS,
    }


FILE_TOOLS = [list_files, search_files]


if __name__ == "__main__":
    from config import DOCS_DIR
    print(list_files.invoke({"folder": str(DOCS_DIR)}))
    print(list_files.invoke({"folder": "C:\\Users"}))
    print(search_files.invoke({"folder": str(DOCS_DIR), "keyword": ".pdf"}))