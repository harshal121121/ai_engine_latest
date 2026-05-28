from prompts.executive_prompt import (
    build_executive_prompt
)

from engine.retrieval_engine import (
    get_relevant_context
)

from services.llm_service import (
    generate_llm_response
)


def extract_section(text, start_tag, end_tag=None):

    try:

        start = text.index(start_tag) + len(start_tag)

        if end_tag:

            end = text.index(end_tag)

            return text[start:end].strip()

        return text[start:].strip()

    except:

        fallback_map = {

            "EXECUTIVE_SUMMARY:":

                "Project quality analysis could not be fully generated. Coverage remains critically low and requires immediate attention.",

            "COVERAGE_RISK:":

                "Insufficient test coverage increases the probability of hidden defects and unstable production deployments.",

            "CODE_QUALITY:":

                "Code maintainability and testing structure require improvement to reduce technical debt and complexity.",

            "SECURITY_INSIGHT:":

                "Uncovered business logic and insufficient validation may expose hidden security vulnerabilities."
        }

        return fallback_map.get(

            start_tag,

            "No insight generated"
        )


def generate_ai_analysis(report_summary):

    # =========================================
    # RETRIEVE RELEVANT CONTEXT
    # =========================================

    repo_context = get_relevant_context(
        report_summary
    )

    # =========================================
    # BUILD PROMPT
    # =========================================

    prompt = build_executive_prompt(

        report_summary,

        repo_context
    )

    # =========================================
    # GENERATE AI RESPONSE
    # =========================================

    ai_response = generate_llm_response(
        prompt
    )

    print("\n==============================")
    print("RAW AI RESPONSE")
    print("==============================\n")

    print(ai_response)

    # =========================================
    # EXTRACT INSIGHTS
    # =========================================

    executive_summary = extract_section(

        ai_response,

        "EXECUTIVE_SUMMARY:",

        "COVERAGE_RISK:"
    )

    coverage_risk = extract_section(

        ai_response,

        "COVERAGE_RISK:",

        "CODE_QUALITY:"
    )

    code_quality = extract_section(

        ai_response,

        "CODE_QUALITY:",

        "SECURITY_INSIGHT:"
    )

    security_insight = extract_section(

        ai_response,

        "SECURITY_INSIGHT:",

        "RECOMMENDATIONS:"
    )

    recommendations_text = extract_section(

        ai_response,

        "RECOMMENDATIONS:"
    )

    # =========================================
    # PARSE RECOMMENDATIONS
    # =========================================

    recommendations = []

    for line in recommendations_text.split("\n"):

        line = line.strip()

        if line.startswith("-"):

            recommendation = line.replace(
                "-",
                ""
            ).strip()

            if recommendation:

                recommendations.append(
                    recommendation
                )

    # =========================================
    # FALLBACK RECOMMENDATIONS
    # =========================================

    if len(recommendations) < 5:

        fallback_recommendations = [

            "Increase unit test coverage for uncovered business-critical modules.",

            "Perform static code analysis to identify maintainability and architectural issues.",

            "Add validation and exception handling for sensitive application workflows.",

            "Improve integration and API testing for production-critical services.",

            "Refactor complex modules to reduce technical debt and improve readability."
        ]

        recommendations.extend(

            fallback_recommendations
        )

    # EXACTLY 5 RECOMMENDATIONS
    recommendations = recommendations[:5]

    # =========================================
    # FINAL JSON OUTPUT
    # =========================================

    return {

        "executiveSummary":

            executive_summary,

        "coverageRiskInsight":

            coverage_risk,

        "codeQualityInsight":

            code_quality,

        "securityInsight":

            security_insight,

        "recommendations":

            recommendations
    }