from typing import TypedDict

"""This module defines the state of the code review process. 
It includes the code snippet being reviewed, 
the programming language, and the results of various reviews 
(security, style, logic) as well as the final report.
"""

class ReviewState(TypedDict, total=False):
    code_snippet: str
    language: str
    security_review: str
    style_review: str
    logic_review: str
    final_report: str