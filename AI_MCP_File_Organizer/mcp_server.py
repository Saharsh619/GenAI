import traceback
from pathlib import Path
from datetime import datetime
import shutil

from mcp.server import MCPServer

mcp = MCPServer("File Organizer")

BASE_DIR = (Path(__file__).parent / "demo_files").resolve()


# Safety: only allow paths inside demo_file
def safe_path(name: str) -> Path:
    path = (BASE_DIR / name).resolve()

    if path != BASE_DIR and BASE_DIR not in path.parents:
        raise ValueError("Access outside demo_file is not allowed.")

    return path


def get_category(extension: str) -> str:
    extension = extension.lower()

    categories = {
        ".pdf": "PDFs",
        ".png": "Images",
        ".jpg": "Images",
        ".jpeg": "Images",
        ".gif": "Images",
        ".webp": "Images",
        ".bmp": "Images",
        ".ppt": "PowerPoint",
        ".pptx": "PowerPoint",
        ".xls": "Excel",
        ".xlsx": "Excel",
        ".csv": "Excel",
        ".doc": "Word",
        ".docx": "Word",
        ".txt": "Text",
        ".py": "Python",
        ".js": "JavaScript",
        ".html": "Web",
        ".css": "Web",
        ".mp4": "Videos",
        ".mkv": "Videos",
        ".mp3": "Audio",
        ".wav": "Audio",
        ".zip": "Archives",
        ".rar": "Archives",
    }

    return categories.get(extension, "Others")


def get_unique_destination(destination: Path) -> Path:
    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_destination = (
            destination.parent
            / f"{destination.stem}_{counter}{destination.suffix}"
        )

        if not new_destination.exists():
            return new_destination

        counter += 1


@mcp.tool()
def list_files() -> str:
    """List all files and folders inside demo_file."""

    if not BASE_DIR.exists():
        return "The demo_file directory does not exist."

    items = sorted(BASE_DIR.iterdir())

    if not items:
        return "The demo_file directory is empty."

    return "\n".join(
        f"{'[FOLDER]' if item.is_dir() else '[FILE]'} {item.name}"
        for item in items
    )


@mcp.tool()
def get_file_info(file_name: str) -> str:
    """Get file size, extension, and last modified date."""

    path = safe_path(file_name)

    if not path.is_file():
        return f"File not found: {file_name}"

    size = path.stat().st_size
    modified = datetime.fromtimestamp(
        path.stat().st_mtime
    ).strftime("%Y-%m-%d %H:%M:%S")

    return (
        f"Name: {path.name}\n"
        f"Extension: {path.suffix}\n"
        f"Size: {size} bytes\n"
        f"Modified: {modified}"
    )


@mcp.tool()
def search_files(query: str) -> str:
    """Search files by filename or extension."""

    results = [
        str(path.relative_to(BASE_DIR))
        for path in BASE_DIR.rglob("*")
        if path.is_file()
        and query.lower() in path.name.lower()
    ]

    if not results:
        return "No matching files found."

    return "\n".join(results)


@mcp.tool()
def get_file_statistics() -> str:
    """Count files by extension and calculate total storage."""

    extension_counts = {}
    total_size = 0
    total_files = 0

    for path in BASE_DIR.rglob("*"):
        if path.is_file():
            extension = path.suffix.lower() or "No extension"
            extension_counts[extension] = (
                extension_counts.get(extension, 0) + 1
            )

            total_size += path.stat().st_size
            total_files += 1

    result = [
        f"Total files: {total_files}",
        f"Total size: {total_size:,} bytes",
        "\nFiles by extension:"
    ]

    for extension, count in sorted(extension_counts.items()):
        result.append(f"{extension}: {count}")

    return "\n".join(result)


@mcp.tool()
def create_folder(folder_name: str) -> str:
    """Create a folder inside demo_file."""

    path = safe_path(folder_name)

    if path.exists():
        return "Folder or file already exists."

    path.mkdir(parents=True)

    return f"Folder created successfully: {folder_name}"



@mcp.tool()
def preview_organization() -> str:
    """Preview how files will be grouped without moving them."""

    try:
        plan = []

        for path in BASE_DIR.iterdir():
            if not path.is_file():
                continue

            category = get_category(path.suffix)
            destination = BASE_DIR / category / path.name

            if destination.exists():
                destination = get_unique_destination(destination)

            plan.append(
                f"{path.name} -> {category}/{destination.name}"
            )

        if not plan:
            return "No files available to organize."

        return "Organization Preview:\n" + "\n".join(plan)

    except Exception as e:
        traceback.print_exc()
        return f"Preview failed: {type(e).__name__}: {e}"



@mcp.tool()
def organize_files(confirm: bool = False) -> str:
    """
    Organize files into category folders.
    Set confirm=True to actually move files.
    """

    if not confirm:
        return (
            "Organization not performed. "
            "First call preview_organization. "
            "Then call organize_files with confirm=True."
        )

    moved_files = []

    for path in list(BASE_DIR.iterdir()):
        if not path.is_file():
            continue

        category = get_category(path.suffix)
        destination_folder = BASE_DIR / category

        destination_folder.mkdir(exist_ok=True)

        destination = get_unique_destination(
            destination_folder / path.name
        )

        shutil.move(str(path), str(destination))

        moved_files.append(
            f"{path.name} -> {category}/{destination.name}"
        )

    if not moved_files:
        return "No files available to organize."

    return (
        "Files organized successfully!\n"
        + "\n".join(moved_files)
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
