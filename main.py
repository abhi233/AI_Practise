
import numpy as np
from qa_generator import generate_test_cases, generate_bdd
from retriever import retrieve_similar
from validator import validate_test_case_format

def main():
    print("=== Level 2 QA AI System ===")
    print("Type 'exit' to quit")

    while True:
        requirement = input("\nEnter Requirement: ")
        if requirement.lower() == "exit":
            break

        context = retrieve_similar(requirement)

        print("\nGenerating Test Cases...")
        test_cases = generate_test_cases(requirement, context)

        if validate_test_case_format(test_cases):
            print("\nGenerated Test Cases:\n")
            print(test_cases)
        else:
            print("⚠ Generated output failed validation.")

        print("\nGenerating BDD...")
        bdd = generate_bdd(requirement, context)
        print("\nGenerated BDD:\n")
        print(bdd)

if __name__ == "__main__":
    main()
