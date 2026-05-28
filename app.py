from config import REPOSITORIES

from services.git_service import (
    clone_or_pull_repo
)

from services.json_parser import (
    load_report
)

from engine.summary_engine import (
    generate_summary
)

from engine.repo_context_engine import (
    build_repo_context
)

from analysis.ai_analysis import (
    generate_ai_analysis
)

from services.save_json import (
    save_json
)

from services.api_service import (
    send_to_api
)

# =========================================
# CLONE / PULL REPOSITORIES
# =========================================

repo_paths = []

for repo in REPOSITORIES:

    repo_path = clone_or_pull_repo(

        repo["url"],

        repo["branch"]
    )

    repo_paths.append(repo_path)

# =========================================
# LOAD COVERAGE REPORT
# =========================================

report = load_report()

# =========================================
# GENERATE SUMMARY
# =========================================

summary = generate_summary(report)

# =========================================
# BUILD VECTOR DATABASE
# =========================================

for repo_path in repo_paths:

    build_repo_context(

    repo_path,

    summary
)

# =========================================
# GENERATE AI ANALYSIS
# =========================================

ai_output = generate_ai_analysis(summary)

# =========================================
# SAVE JSON
# =========================================

save_json(ai_output)

# =========================================
# SEND TO API
# =========================================

status, response = send_to_api(
    ai_output
)

print(status)
print(response)