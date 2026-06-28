def is_safe_report(levels):
    # Check if the list has at least 2 levels
    if len(levels) < 2:
        return False  # Not enough data to decide
    
    # Determine direction: 1 for increasing, -1 for decreasing
    if levels[1] > levels[0]:
        direction = 1
    elif levels[1] < levels[0]:
        direction = -1
    else:
        return False  # Adjacent equal levels not allowed
    
    # Check all adjacent pairs
    for i in range(len(levels) - 1):
        diff = levels[i+1] - levels[i]
        
        # Direction consistency check
        if direction == 1 and diff <= 0:
            return False
        if direction == -1 and diff >= 0:
            return False
        
        # Difference magnitude check
        if abs(diff) < 1 or abs(diff) > 3:
            return False
        
    return True

def count_safe_reports(input_lines):
    safe_count = 0
    
    for line in input_lines:
        if not line.strip():
            continue  # skip empty lines
        levels = list(map(int, line.strip().split()))
        if is_safe_report(levels):
            safe_count += 1
            
    return safe_count

if __name__ == "__main__":
    # Example input from the problem statement
    example_reports = [
        "7 6 4 2 1",
        "1 2 7 8 9",
        "9 7 6 2 1",
        "1 3 2 4 5",
        "8 6 4 4 1",
        "1 3 6 7 9"
    ]
    
    result = count_safe_reports(example_reports)
    print(f"Number of safe reports: {result}")
    
    # To run this on your actual input file, you could use:
    # with open("input.txt", "r") as f:
    #     lines = f.readlines()
    # print(count_safe_reports(lines))

