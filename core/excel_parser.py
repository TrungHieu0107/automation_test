import pandas as pd
from typing import List
from .models import TestCase, TestStep

def parse_excel(file_path: str) -> List[TestCase]:
    """
    Parses an Excel file into a list of TestCase objects.
    Expected columns: TestName, Step, Action, Selector, Value, Expected
    """
    try:
        df = pd.read_excel(file_path)
    except Exception as e:
        raise ValueError(f"Failed to read Excel file: {e}")

    # clean keys
    df.columns = [c.strip() for c in df.columns]
    
    required_columns = {'TestName', 'Step', 'Action'}
    if not required_columns.issubset(df.columns):
        raise ValueError(f"Excel file missing required columns: {required_columns - set(df.columns)}")

    # Fill NaN values to avoid issues with empty cells
    df = df.fillna('')

    test_cases = []
    grouped = df.groupby('TestName')

    for test_name, group in grouped:
        steps = []
        # Sort by step number just in case
        group = group.sort_values('Step')
        
        for _, row in group.iterrows():
            step = TestStep(
                step_number=int(row['Step']) if row['Step'] != '' else 0,
                action=str(row['Action']).strip().lower(),
                selector=str(row['Selector']).strip() if row['Selector'] else None,
                value=str(row['Value']) if row['Value'] else None,
                expected=str(row['Expected']) if row['Expected'] else None
            )
            steps.append(step)
        
        test_cases.append(TestCase(name=str(test_name), steps=steps))
    
    return test_cases
