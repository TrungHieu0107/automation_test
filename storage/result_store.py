import json
import os
from typing import List
from dataclasses import asdict
from core.models import TestResult

def save_results(results: List[TestResult], output_dir: str):
    """Saves the test results to a JSON file."""
    os.makedirs(output_dir, exist_ok=True)
    
    data = [asdict(result) for result in results]
    
    file_path = os.path.join(output_dir, "test_results.json")
    
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)
        
    return file_path
