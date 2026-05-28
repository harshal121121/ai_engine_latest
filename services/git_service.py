import os
import git

BASE_REPO_DIR = "repositories"


def clone_or_pull_repo(repo_url, branch="main"):

    repo_name = repo_url.split("/")[-1].replace(".git", "")

    repo_path = os.path.join(

        BASE_REPO_DIR,

        repo_name
    )

    os.makedirs(BASE_REPO_DIR, exist_ok=True)

    # FIRST BUILD → CLONE
    if not os.path.exists(repo_path):

        print(f"\nCloning Repository: {repo_name}")

        git.Repo.clone_from(

            repo_url,

            repo_path,

            branch=branch
        )

    # NEXT BUILD → PULL
    else:

        print(f"\nPulling Latest Changes: {repo_name}")

        repo = git.Repo(repo_path)

        repo.remotes.origin.pull()

    return repo_path