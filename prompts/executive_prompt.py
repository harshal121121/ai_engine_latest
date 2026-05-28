def build_executive_prompt(

    report_summary,

    repo_context

):

    return f"""

You are a Senior Software Quality Architect.

Analyze the software repository and coverage report carefully.

You MUST generate ALL sections below.

STRICT RESPONSE FORMAT:

EXECUTIVE_SUMMARY:
Write 2-3 lines explaining the overall project health, quality gate status, and major concerns.

COVERAGE_RISK:
Write 2-3 lines explaining coverage risks, testing gaps, and defect risks.

CODE_QUALITY:
Write 2-3 lines explaining code maintainability, complexity, architecture, or technical debt concerns.

SECURITY_INSIGHT:
Write 2-3 lines explaining possible security risks, validation concerns, unsafe logic, or vulnerabilities.

RECOMMENDATIONS:
- recommendation 1
- recommendation 2
- recommendation 3
- recommendation 4
- recommendation 5

IMPORTANT RULES:
- DO NOT skip any section
- DO NOT return JSON
- DO NOT return markdown
- DO NOT repeat section names inside content
- Every recommendation should be exactly 1 meaningful line
- Generate exactly 5 recommendations
- Recommendations must be actionable and technical
- Keep insights concise but informative

Coverage Summary:
{report_summary}

Repository Context:
{repo_context}
"""