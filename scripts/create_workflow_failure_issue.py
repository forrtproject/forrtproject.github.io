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
    """Return the number of the open issue titled exactly `title`, None if
    there is none, or raise RuntimeError if the lookup fails.

    The search only narrows the list: it matches words, so near titles such as
    "Curated Resources Processing" and "Curated Resources Validation" are both
    returned, and the exact comparison below picks the right one.
    """
    result = subprocess.run(
        ['gh', 'issue', 'list',
         '--state', 'open',
         '--search', f'"{title}" in:title',
         '--json', 'number,title',
         '--limit', '100'],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"gh issue list exited {result.returncode}: {result.stderr.strip()}")
    try:
        issues = json.loads(result.stdout)
        matches = [issue['number'] for issue in issues if issue['title'] == title]
    except (ValueError, TypeError, KeyError) as e:
        raise RuntimeError(f"unexpected gh issue list output: {e}") from e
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
