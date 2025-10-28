from unidiff import PatchSet
from io import StringIO


def validate_diff(diff: str) -> dict:
    """
    Validate a unified diff string and return detailed structured results.

    Returns:
        {
            "valid": bool,
            "message": str,
            "errors": [ { "file": str, "hunk_header": str, "reason": str } ],
            "file_count": int,
            "hunk_count": int
        }
    """
    result = {
        "valid": False,
        "message": "",
        "errors": [],
        "file_count": 0,
        "hunk_count": 0
    }

    try:
        patch = PatchSet(StringIO(diff))
        result["file_count"] = len(patch)

        # Check for empty diffs
        if not patch:
            result["message"] = "Diff is empty."
            return result

        total_hunks = 0
        for patched_file in patch:
            for hunk in patched_file:
                total_hunks += 1

                # Validate line counts
                actual_source = sum(1 for l in hunk if l.is_removed or l.is_context)
                actual_target = sum(1 for l in hunk if l.is_added or l.is_context)

                if actual_source != hunk.source_length:
                    result["errors"].append({
                        "file": patched_file.path,
                        "hunk_header": str(hunk),
                        "reason": f"Source length mismatch (expected {hunk.source_length}, got {actual_source})."
                    })

                if actual_target != hunk.target_length:
                    result["errors"].append({
                        "file": patched_file.path,
                        "hunk_header": str(hunk),
                        "reason": f"Target length mismatch (expected {hunk.target_length}, got {actual_target})."
                    })

        result["hunk_count"] = total_hunks

        if result["errors"]:
            result["message"] = f"Found {len(result['errors'])} structural issue(s) in the diff."
        else:
            result["valid"] = True
            result["message"] = "Diff is valid and well-formed."

    except Exception as e:
        result["message"] = f"Failed to parse diff: {str(e)}"
        result["errors"].append({"file": None, "hunk_header": None, "reason": str(e)})

    return result
