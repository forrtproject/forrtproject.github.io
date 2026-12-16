#!/usr/bin/env python3
"""
Report failed data processing workflow steps as GitHub issues.

If an open issue already has the exact title for the failed step, the script
adds a comment with the new run's link instead of opening another issue. If
that lookup fails, it reports nothing rather than risk a duplicate issue.
"""
import json
import os
import sys
import subprocess
from datetime import datetime, timezone

def sanitize_string(s):
    """
    Sanitize a string to ensure clean issue content.
    
    Args:
        s: Any value (will be converted to string if not already)
        
    Returns:
        str: Sanitized string with control characters removed and whitespace normalized
    """
    if not isinstance(s, str):
        s = str(s)
    # Replace newlines, carriage returns, and tabs with spaces
    s = s.replace('\n', ' ').replace('\r', ' ').replace('\t', ' ')
    # Remove any other control characters (ASCII < 32, excluding space which is 32)
    s = ''.join(char for char in s if ord(char) >= 32)
    return s.strip()

def find_open_issue(title):
    """Return the lowest number among open issues titled exactly `title`, None
    if there is none, or raise RuntimeError if the lookup fails.

    Reads every page of open issues from the REST API rather than the search
    index, which can lag behind a just-opened issue and caps results at 100.
    The REST list includes pull requests, so those are skipped.
    """
    result = subprocess.run(
        ['gh', 'api', '--paginate', '--slurp',
         'repos/{owner}/{repo}/issues?state=open&per_page=100'],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"gh api exited {result.returncode}: {result.stderr.strip()}")
    try:
        pages = json.loads(result.stdout)
    except ValueError as e:
        raise RuntimeError(f"gh api returned invalid JSON: {e}") from e
    if not isinstance(pages, list) or not all(isinstance(page, list) for page in pages):
        raise RuntimeError("gh api did not return a list of issue pages")
    matches = []
    for issue in (issue for page in pages for issue in page):
        if not (isinstance(issue, dict) and isinstance(issue.get('number'), int)
                and isinstance(issue.get('title'), str)):
            raise RuntimeError(f"unexpected issue in gh api output: {str(issue)[:200]}")
        if 'pull_request' not in issue and issue['title'] == title:
            matches.append(issue['number'])
    return min(matches) if matches else None


def create_issue(step_name, error_message, workflow_run_url):
    """Open an issue for a failed workflow step, or comment on the open one."""
    timestamp = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')

    # Sanitize inputs
    step_name = sanitize_string(step_name)
    error_message = sanitize_string(error_message) if error_message else "Step failed with unknown error"
    workflow_run_url = sanitize_string(workflow_run_url) if workflow_run_url else "URL not available"

    title = f"Data Processing Failure: {step_name}"

    try:
        subprocess.run(['gh', '--version'], capture_output=True, text=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"❌ GitHub CLI (gh) is not available or not authenticated: {e}")
        return False

    try:
        existing = find_open_issue(title)
    except (RuntimeError, OSError) as e:
        print(f"❌ Could not check for an open issue titled '{title}', so none was created or updated: {e}")
        return False

    if existing is not None:
        comment = f"""## Failed again

**Date:** {timestamp}

```
{error_message}
```

View the workflow run: {workflow_run_url}

---
*This comment was automatically added by the data processing workflow.*
"""
        command = ['gh', 'issue', 'comment', str(existing), '--body', comment]
        action = f"Comment added to open issue #{existing}"
    else:
        body = f"""## Data Processing Workflow Failure

**Date:** {timestamp}
**Failed Step:** {step_name}

### Error Details

```
{error_message}
```

### Workflow Run

View the full workflow run: {workflow_run_url}

### Action Required

Please investigate the failure and fix any issues with the data sources, scripts, or workflow configuration.

---
*This issue was automatically created by the data processing workflow.*
"""
        command = ['gh', 'issue', 'create',
                   '--title', title,
                   '--body', body,
                   '--label', 'bug,data-processing,automated']
        action = "Issue created"

    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ {command[2].capitalize()} failed: {e}")
        print(f"stdout: {e.stdout}")
        print(f"stderr: {e.stderr}")
        return False
    except OSError as e:
        print(f"❌ Error running gh: {e}")
        return False
    print(f"✅ {action}.")
    print(result.stdout)
    return True

def main():
    # Get step information from environment variables or command line
    step_name = os.getenv('FAILED_STEP_NAME', 'Unknown Step')
    error_message = os.getenv('FAILED_STEP_ERROR', '')
    workflow_run_url = os.getenv('WORKFLOW_RUN_URL', '')
    
    # Allow command line arguments to override
    if len(sys.argv) > 1:
        step_name = sys.argv[1]
    if len(sys.argv) > 2:
        error_message = sys.argv[2]
    if len(sys.argv) > 3:
        workflow_run_url = sys.argv[3]
    
    print(f"⚠️ Reporting failed step: {step_name}")
    if create_issue(step_name, error_message, workflow_run_url):
        return 0
    else:
        return 1

if __name__ == '__main__':
    sys.exit(main())
