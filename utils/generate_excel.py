import pandas as pd
import os

def create_example_excel():
    data = [
        # Test Case 1: Simple Google Search (might fail if selectors change, but good example)
        # Actually let's use example.com as strict example
        {
            "TestName": "ExampleDomainCheck",
            "Step": 1,
            "Action": "open",
            "Selector": "",
            "Value": "https://example.com",
            "Expected": ""
        },
        {
            "TestName": "ExampleDomainCheck",
            "Step": 2,
            "Action": "assert_text",
            "Selector": "h1",
            "Value": "",
            "Expected": "Example Domain"
        },
        {
            "TestName": "ExampleDomainCheck",
            "Step": 3,
            "Action": "wait",
            "Selector": "",
            "Value": "2",
            "Expected": ""
        },
        # Test Case 2: Intentional Failure
        {
            "TestName": "IntentionalFail",
            "Step": 1,
            "Action": "open",
            "Selector": "",
            "Value": "https://example.com",
            "Expected": ""
        },
        {
            "TestName": "IntentionalFail",
            "Step": 2,
            "Action": "assert_text",
            "Selector": "h1",
            "Value": "",
            "Expected": "This Text Does Not Exist"
        }
    ]
    
    df = pd.DataFrame(data)
    
    # Reorder columns to match expectation
    columns = ["TestName", "Step", "Action", "Selector", "Value", "Expected"]
    df = df[columns]
    
    output_path = "example_tests.xlsx"
    df.to_excel(output_path, index=False)
    print(f"Created {output_path}")

if __name__ == "__main__":
    create_example_excel()
