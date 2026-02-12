from github_service import (
    get_user_repositories,
    get_repo_collaborators,
    get_repo_teams
)
from datetime import datetime


def get_permission_string(collab):
    """Extract permission information from collaborator data"""
    # First check for role_name (preferred)
   
    # Otherwise, check the permissions object
    if "permissions" in collab:
        perms = collab["permissions"]
        return perms
    
    return "unknown"


def format_report(repos):
    """Format the audit report as a string"""
    report = []
    report.append("=" * 100)
    report.append("GITHUB REPOSITORY AUDIT REPORT")
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("=" * 100)
    report.append("")

    for repo in repos:
        repo_name = repo["name"]
        repo_url = repo["html_url"]
        repo_description = repo.get("description", "No description")
        is_private = repo["private"]
        
        report.append(f"\nRepository: {repo_name}")
        report.append(f"URL: {repo_url}")
        report.append(f"Description: {repo_description}")
        report.append(f"Private: {'Yes' if is_private else 'No'}")
        report.append("-" * 100)
        
        # Get collaborators
        try:
            print(f"  Fetching collaborators for {repo_name}...")
            collaborators = get_repo_collaborators(repo_name)
            
            if collaborators:
                report.append("  COLLABORATORS:")
                for collab in collaborators:
                    login = collab.get("login", "Unknown")
                    permission = get_permission_string(collab)
                    collab_type = collab.get("type", "Unknown")
                    report.append(f"    - {login} | Role: {permission} | Type: {collab_type}")
            else:
                report.append("  COLLABORATORS: None")
        except Exception as e:
            report.append(f"  COLLABORATORS: Error fetching - {str(e)}")
        
        # Get teams
        try:
            print(f"  Fetching teams for {repo_name}...")
            teams = get_repo_teams(repo_name)
            
            if teams:
                report.append("  TEAMS:")
                for team in teams:
                    team_name = team.get("name", "Unknown")
                    team_permission = team.get("permission", "Unknown")
                    team_slug = team.get("slug", "Unknown")
                    report.append(f"    - {team_name} ({team_slug}) | Permission: {team_permission}")
            else:
                report.append("  TEAMS: None")
        except Exception as e:
            report.append(f"  TEAMS: Error fetching - {str(e)}")
        
        report.append("")
    
    return "\n".join(report)


def save_report(content, filename="repositories_audit.txt"):
    """Save the report to a text file"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"\nReport saved to: {filename}")


def run_audit():
    print("Fetching repositories...")
    repos = get_user_repositories()
    print(f"Total repos: {len(repos)}\n")

    if repos:
        print("Generating audit report...")
        report_content = format_report(repos)
        
        # Save to file
        save_report(report_content)
        
        # Also print to console
        print("\n" + report_content)
    else:
        print("No repositories found.")


if __name__ == "__main__":
    run_audit()
