import json


def generate_summary(report):

    risky_files = []

    modules = report.get("modules", [])

    for module in modules:

        coverage = module.get(
            "coverage", 100
        )

        if coverage < 50:

            risky_files.append({

                "file": module.get("name"),

                "coverage": coverage,

                "risk": module.get(
                    "riskLevel",
                    "MEDIUM"
                )
            })

    summary = {

        "qualityGate":
            report.get("summary", {}).get(
                "qualityGate"
            ),

        "overallCoverage":
            report.get("summary", {}).get(
                "overallLineCoverage"
            ),

        "riskyFiles":
            risky_files[:10]
    }

    return json.dumps(summary, indent=4)