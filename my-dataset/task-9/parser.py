# Simple parser for dataset validation

def validate_output(output):
    if not isinstance(output, list):
        return False

    for item in output:
        if not isinstance(item, str):
            return False

    return True