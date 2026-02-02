from optimizer import generate_prompt_variations
from evaluator import evaluate_prompt

def main():
    print("\n🤖 AI Prompt Optimizer")
    print("-" * 40)

    original_prompt = input("Enter your original prompt:\n")

    print("\n🔁 Generating improved prompts...\n")
    prompts = generate_prompt_variations(original_prompt)

    results = []

    for i, p in enumerate(prompts, 1):
        print(f"\n🧪 Testing Prompt Version {i}")
        scores, response = evaluate_prompt(p)

        results.append({
            "prompt": p,
            "scores": scores,
            "response": response
        })

        print("Scores:", scores)

    best = max(results, key=lambda x: x["scores"]["overall_score"])

    print("\n🏆 BEST PROMPT SELECTED")
    print("-" * 40)
    print(best["prompt"])

    print("\n📌 Reasoning Scores:")
    print(best["scores"])

if __name__ == "__main__":
    main()
