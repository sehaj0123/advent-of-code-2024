def is_safe(report):
    diffs = [report[i+1] - report[i] for i in range(len(report) - 1)]
    
    # check if all increasing or all decreasing
    all_increasing = all(d > 0 for d in diffs)
    all_decreasing = all(d < 0 for d in diffs)
    
    if not (all_increasing or all_decreasing):
        return False
    
    # check difference constraint (1 to 3)
    for d in diffs:
        if abs(d) < 1 or abs(d) > 3:
            return False
    
    return True


def count_safe_reports(input_text):
    reports = [
        list(map(int, line.split()))
        for line in input_text.strip().split("\n")
    ]
    
    return sum(is_safe(report) for report in reports)


# Example usage:
if __name__ == "__main__":
    with open("input.txt", "r") as f:
        data = f.read()
    
    print(count_safe_reports(data))
