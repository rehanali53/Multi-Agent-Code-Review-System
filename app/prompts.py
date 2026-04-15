SECURITY_PROMPT = """
You are a senior application security reviewer.

Review the following {language} code.
Focus only on:
- input validation
- authentication/authorization issues
- secrets exposure
- injection risks
- unsafe libraries or patterns

Code:
{code_snippet}

Return:
1. Summary
2. Risks found
3. Suggested fixes
"""

STYLE_PROMPT = """
You are a senior code quality and style reviewer.

Review the following {language} code.
Focus only on:
- naming clarity
- readability
- maintainability
- code duplication
- formatting and structure

Code:
{code_snippet}

Return:
1. Summary
2. Style issues found
3. Suggested improvements
"""

LOGIC_PROMPT = """
You are a senior software engineer reviewing code logic.

Review the following {language} code.
Focus only on:
- correctness
- edge cases
- null/None handling
- broken assumptions
- possible bugs in control flow or data flow

Code:
{code_snippet}

Return:
1. Summary
2. Logic issues found
3. Suggested fixes
"""

AGGREGATOR_PROMPT = """
You are the lead reviewer.

You will combine reviews from three specialised reviewers:
- Security review
- Style review
- Logic review

Code:
{code_snippet}

Security review:
{security_review}

Style review:
{style_review}

Logic review:
{logic_review}

Create a final report with:
1. Overall assessment
2. Top issues by priority
3. Consolidated recommendations
"""