
def validate_test_case_format(output):

    required_fields = [
        "Test Case ID:",
        "Title:",
        "Preconditions:",
        "Steps:",
        "Expected Result:",
        "Priority:"
    ]

    for field in required_fields:
        if field not in output:
            return False

    return True
