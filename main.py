import re
import os


def get_user_input():
    print("===== Git Repository Sync Automation =====\n")

    project_name = input("Project Name: ").strip()

    github_url = input("GitHub SSH URL: ").strip()

    gitlab_url = input("GitLab SSH URL: ").strip()

    base_directory = input("Local Base Directory: ").strip()

    sync_interval = input("Sync Interval (Minutes): ").strip()

    return {
        "project_name": project_name,
        "github_url": github_url,
        "gitlab_url": gitlab_url,
        "base_directory": base_directory,
        "sync_interval": sync_interval
    }


def main():
    config = get_user_input()

    print("\n===== Validating Configuration =====")

    if not validate_config(config):
        print("\nConfiguration validation failed.")
        return

    config["sync_interval"] = int(config["sync_interval"])

    print("\nConfiguration validation successful!")

    print("\n===== Repository Configuration =====")

    print(f"Project Name: {config['project_name']}")
    print(f"GitHub URL: {config['github_url']}")
    print(f"GitLab URL: {config['gitlab_url']}")
    print(f"Base Directory: {config['base_directory']}")
    print(f"Sync Interval: {config['sync_interval']} minutes")


def validate_project_name(project_name):
    if not project_name:
        return False

    pattern = r"^[a-zA-Z0-9_-]+$"

    if not re.match(pattern, project_name):
        return False

    return True


def validate_git_url(url):
    if not url:
        return False

    github_pattern = r"^git@github\.com:[a-zA-Z0-9_-]+/[a-zA-Z0-9_.-]+\.git$"

    gitlab_pattern = r"^ssh://git@[^/:\s]+:[0-9]+/[a-zA-Z0-9_./-]+\.git$"

    if re.match(github_pattern, url):
        return True

    if re.match(gitlab_pattern, url):
        return True

    return False


def validate_base_directory(path):
    if not path:
        return False

    if os.path.exists(path):
        if not os.path.isdir(path):
            return False

        if not os.access(path, os.W_OK | os.X_OK):
            return False

        return True

    parent_directory = os.path.dirname(os.path.abspath(path))

    if not os.path.isdir(parent_directory):
        return False

    if not os.access(parent_directory, os.W_OK | os.X_OK):
        return False

    return True


def validate_sync_interval(interval):
    if not interval:
        return False

    if not interval.isdigit():
        return False

    if int(interval) <= 0:
        return False

    return True


def validate_config(config):
    errors = []

    if not validate_project_name(config["project_name"]):
        errors.append("Invalid project name.")

    if not validate_git_url(config["github_url"]):
        errors.append("Invalid GitHub SSH URL.")

    if not validate_git_url(config["gitlab_url"]):
        errors.append("Invalid GitLab SSH URL.")

    if not validate_base_directory(config["base_directory"]):
        errors.append("Invalid local base directory.")

    if not validate_sync_interval(config["sync_interval"]):
        errors.append("Invalid sync interval.")

    if errors:
        for error in errors:
            print(f"[ERROR] {error}")

        return False

    return True


if __name__ == "__main__":
    main()

