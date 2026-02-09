import tempfile, hashlib
from git     import Repo
from pathlib import Path


#TODO: .env?
CACHE_DIR = Path("./cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def clone_directory(repository: str) -> Path:
    global CACHE_DIR
    
    repo_hash = hashlib.sha1(repository.encode()).hexdigest()[:10]
    repo_dir  = CACHE_DIR / f"repo_{repo_hash}"

    # Check if repo has already been cloned
    if repo_dir.exists():
        print(f"[{__name__}][!] Using cached repository at: { repo_dir }. Delete this directory if you'd wish to re-fetch it.")
        return repo_dir

    Repo.clone_from(repository, repo_dir)
    
    print(f"[{__name__}] Repository { repository } cloned to: { repo_dir }")
    return repo_dir
