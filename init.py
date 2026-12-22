import io
import json
import os
import shutil
import subprocess
import urllib.request
import zipfile
from pathlib import Path

npm_path = shutil.which("npm")

FILES_TO_REMOVE = [
    ".gitignore",
    ".github",
    "README.md",
    "Makefile",
    "init.py",
]


# Windows-specific input function to handle console input correctly when running the script
# from curl directly
def win_input(prompt=""):
    print(prompt, end="", flush=True)
    with open("CON", "r") as console:
        return console.readline().strip()


if os.name == "nt":
    input = win_input


def download_github_repo(
    owner: str, repo: str, branch: str = "main", dest_dir: str = "."
):
    url = f"https://github.com/{owner}/{repo}/archive/refs/heads/{branch}.zip"
    dest_path = Path(dest_dir)
    dest_path.mkdir(parents=True, exist_ok=True)

    with urllib.request.urlopen(url) as response:
        zip_data = io.BytesIO(response.read())
        with zipfile.ZipFile(zip_data) as zf:
            root_folder = f"{repo}-{branch}/"
            for member in zf.infolist():
                if member.is_dir():
                    continue
                rel_path = member.filename.removeprefix(root_folder)
                target = dest_path / rel_path
                target.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member) as src, open(target, "wb") as dst:
                    dst.write(src.read())


def replace_in_files(file_paths: list[str], old_str: str, new_str: str):
    for file_path in file_paths:
        path = Path(file_path)
        if path.is_file():
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            content = content.replace(old_str, new_str)
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)


def replace_lit_prefixes(new_prefix: str):
    file_paths = []
    for root, _, files in os.walk("."):
        for file in files:
            if file.endswith((".ts", ".html")):
                file_paths.append(os.path.join(root, file))

    replace_in_files(file_paths, "ls-", f"{new_prefix}-")


def replace_package_name(new_name: str):
    package_json_path = Path("package.json")
    if package_json_path.is_file():
        with open(package_json_path, "r", encoding="utf-8") as f:
            content = f.read()
        content = content.replace('"name": "lit-starter"', f'"name": "{new_name}"')
        with open(package_json_path, "w", encoding="utf-8") as f:
            f.write(content)

    index_html_path = Path("public/index.html")
    if index_html_path.is_file():
        with open(index_html_path, "r", encoding="utf-8") as f:
            content = f.read()
        content = content.replace(
            "<title>lit-starter</title>", f"<title>{new_name}</title>"
        )
        with open(index_html_path, "w", encoding="utf-8") as f:
            f.write(content)


def get_git_root(path: Path | str = ".") -> Path | None:
    try:
        root = subprocess.check_output(
            ["git", "-C", str(path), "rev-parse", "--show-toplevel"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        return Path(root)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def set_biome_ignore_file_root():
    git_root = get_git_root()
    if git_root is None:
        print(
            "Not inside a Git repository. Couldn't apply biome.json ignorefile setting (vcs.root)."
        )
        return

    biome_config_file = git_root / "biome.json"
    if not biome_config_file.is_file():
        print(
            f"biome.json not found in the Git root directory ({git_root}). Couldn't apply ignorefile setting."
        )
        return

    with open(biome_config_file, "r", encoding="utf-8") as f:
        biome_config = json.load(f)

    if "vcs" not in biome_config:
        biome_config["vcs"] = {}

    rel_path = git_root.relative_to(Path.cwd())
    biome_config["vcs"]["root"] = str(rel_path)

    with open(biome_config_file, "w", encoding="utf-8") as f:
        json.dump(biome_config, f, indent=4)


def install_dependencies():
    if npm_path is None:
        return
    try:
        subprocess.run([npm_path, "install"], check=True)
    except FileNotFoundError:
        print(
            "npm is not installed. Please install Node.js and npm to install dependencies."
        )
    except subprocess.CalledProcessError as e:
        print(f"An error occurred while installing dependencies: {e}")


def format_code_with_biome():
    if npm_path is None:
        return
    try:
        subprocess.run([npm_path, "run", "format"], check=True)
    except FileNotFoundError:
        print("Biome is not installed. Please install Biome to format the code.")
    except subprocess.CalledProcessError as e:
        print(f"An error occurred while formatting the code: {e}")


if __name__ == "__main__":
    owner = "matthiasharzer"
    repo = "lit-starter"
    branch = "main"
    dest_dir = "."

    download_github_repo(owner, repo, branch, dest_dir)

    for file in FILES_TO_REMOVE:
        path = Path(dest_dir) / file
        if path.is_dir():
            shutil.rmtree(path)
        elif path.is_file():
            path.unlink()

    package_name = input("Enter the new package name [lit-starter]: ").strip()
    if not package_name:
        package_name = "lit-starter"
    replace_package_name(package_name)

    new_prefix = input("Enter the new prefix for your web-components [ls]: ").strip()
    if not new_prefix:
        new_prefix = "ls"
    new_prefix = new_prefix.removesuffix("-")

    delete_go = input("Do you want to delete the ui.go file? [y/N]: ").strip().lower()
    if delete_go == "y":
        go_file = Path("ui.go")
        if go_file.is_file():
            go_file.unlink()

    replace_lit_prefixes(new_prefix)
    set_biome_ignore_file_root()

    if npm_path is None:
        print(
            "npm is not installed. Please install Node.js and npm to install dependencies."
        )
    else:
        install_dependencies()
        format_code_with_biome()
