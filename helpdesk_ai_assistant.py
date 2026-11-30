import json

# =====================================================
# D1 - JSON TICKET REQUEST
# =====================================================

print("\n===== D1 - JSON TICKET REQUEST =====\n")

ticket_json = '''
{
    "employee_id": 101,
    "department": "HR",
    "question": "My laptop is connected to Wi-Fi but internet is not working"
}
'''

ticket = json.loads(ticket_json)

print("Employee ID:", ticket["employee_id"])
print("Department :", ticket["department"])
print("Question   :", ticket["question"])

response = {
    "employee_id": ticket["employee_id"],
    "detected_category": "Network",
    "suggested_action": "Check Wi-Fi settings and restart network adapter."
}

print("\nResponse JSON:")

print(
    json.dumps(
        response,
        indent=4
    )
)

# =====================================================
# D2 - FAQ KNOWLEDGE BASE RETRIEVAL
# =====================================================

print("\n===== D2 - FAQ KNOWLEDGE BASE =====\n")

faq = {
    "password reset":
        "Use the company password reset portal. Never share your password with anyone.",

    "wifi internet":
        "Check whether Wi-Fi is enabled, reconnect to the approved network, and restart the network adapter. Contact IT if the issue continues.",

    "software access":
        "Raise an access request through the approved company service desk and include the business reason.",

    "laptop overheating":
        "Save your work, close unnecessary applications, keep ventilation areas clear and contact IT support if overheating continues.",

    "locked account":
        "Use the approved account unlock process or contact the IT service desk. Do not share passwords or one-time codes."
}

question = input(
    "\nEnter a helpdesk question: "
).lower()

found = False

for keyword, answer in faq.items():

    if keyword in question:

        print("\nApproved Guidance:")
        print(answer)

        found = True
        break

if not found:

    print(
        "\nI could not find a verified answer. Please contact the IT service desk."
    )

print("\nWhy retrieval is safer:")

print(
    "Retrieval uses approved company guidance and reduces the risk of incorrect answers."
)

# =====================================================
# D3 - RULE BASED AGENT WORKFLOW
# =====================================================

print("\n===== D3 - RULE BASED AGENT =====\n")


def classify_issue(question):

    question = question.lower()

    if "wifi" in question or "internet" in question:
        return "Network"

    elif "password" in question or "account" in question:
        return "Access"

    elif "laptop" in question or "hardware" in question:
        return "Hardware"

    elif "software" in question:
        return "Software"

    else:
        return "Unknown"


def search_faq(question):

    question = question.lower()

    for keyword, answer in faq.items():

        if keyword in question:
            return answer

    return None


def helpdesk_agent(question):

    category = classify_issue(question)

    guidance = search_faq(question)

    if guidance:

        result = {
            "category": category,
            "action": guidance,
            "status": "Resolved via FAQ"
        }

    else:

        result = {
            "category": category,
            "action": "Contact IT Service Desk",
            "status": "Escalated"
        }

    return result


user_question = input(
    "\nEnter issue for Agent: "
)

result = helpdesk_agent(user_question)

print("\nAgent Response:")

print(
    json.dumps(
        result,
        indent=4
    )
)

print("\n===== THEORY ANSWERS =====\n")

print("Rule-Based Automation Components:")
print("1. Keyword Matching")
print("2. Issue Classification")
print("3. FAQ Retrieval")
print("4. JSON Response Generation")

print("\nRequirements for a Genuine LLM-Powered Agent:")
print("1. Large Language Model (GPT/Llama)")
print("2. Vector Database")
print("3. Embedding Model")
print("4. Tool Calling Capability")
print("5. Authentication and Authorization")
print("6. Ticketing System Integration")
print("7. Monitoring and Safety Controls")
print("8. Human Approval Workflow")