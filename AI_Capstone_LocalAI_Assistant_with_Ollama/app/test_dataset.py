import pandas as pd
from app.llm.ollama_client import generate_response


def main():

    # Load dataset
    df = pd.read_csv("data//sample//sample_dataset.csv")

    print("\n===== RUNNING ASSISTANT TESTS =====")

    results = []

    # Process each question
    for index, row in df.iterrows():

        question = row["question"]
        system_prompt = row["system_prompt"]

        print(f"\nTest {index + 1}")
        print("Question:", question)

        try:
            answer = generate_response(
                question,
                system_prompt
            )

            print("Assistant:", answer)

            results.append({
                "id": row["id"],
                "question": question,
                "answer": answer,
                "status": "Success"
            })

        except Exception as error:

            print("Error:", error)

            results.append({
                "id": row["id"],
                "question": question,
                "answer": str(error),
                "status": "Failed"
            })

    # Save results
    results_df = pd.DataFrame(results)

    results_df.to_csv(
        "data/test_results.csv",
        index=False
    )

    print("\n===== TEST SUMMARY =====")
    print("Total tests:", len(results_df))
    print("Successful:", (results_df["status"] == "Success").sum())
    print("Failed:", (results_df["status"] == "Failed").sum())

    print("\nResults saved to data/test_results.csv")


if __name__ == "__main__":
    main()