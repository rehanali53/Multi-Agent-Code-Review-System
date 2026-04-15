from graph import build_graph
from sample_input import sample_code

app = build_graph()

initial_state = {
    "code_snippet": sample_code,
    "language": "Python"
}

result = app.invoke(initial_state)

print("\n===== SECURITY REVIEW =====\n")
print(result.get("security_review", ""))

print("\n===== STYLE REVIEW =====\n")
print(result.get("style_review", ""))

print("\n===== LOGIC REVIEW =====\n")
print(result.get("logic_review", ""))

print("\n===== FINAL REPORT =====\n")
print(result.get("final_report", ""))