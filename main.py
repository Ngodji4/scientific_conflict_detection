import json
from pathlib import Path
from llm_client import LLMClient

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
PROMPTS_DIR = BASE_DIR / "prompts"
RESULTS_DIR = BASE_DIR / "results"

STRATEGIES = ["zero_shot", "few_shot"]

CONFLICT_TYPES = {
    "contradictory_results",
    "methodological_disagreement",
    "replication_failure",
    "definition_scope_mismatch",
    "effect_size_disagreement",
    "outdated_information"
}


def load_text(path):
    return path.read_text(encoding="utf-8").strip()


def build_prompt(strategy, paper_a, paper_b):

    template = load_text(
        PROMPTS_DIR / f"{strategy}.txt"
    )

    return (
        template
        .replace("{paper_a}", paper_a)
        .replace("{paper_b}", paper_b)
    )


def validate_response(result):

    required = {
        "conflicting_claim",
        "conflict_type",
        "explanation"
    }

    if not isinstance(result, dict):
        return False

    if set(result) != required:
        return False

    if not all(
        isinstance(result[key], str) and result[key].strip()
        for key in required
    ):
        return False

    return result["conflict_type"] in CONFLICT_TYPES


def main():

    llm = LLMClient()
    RESULTS_DIR.mkdir(exist_ok=True)

    for pair_dir in sorted(DATA_DIR.glob("pair*")):

        if not pair_dir.is_dir():
            continue

        paper_a = load_text(
            pair_dir / "abstract_a.txt"
        )

        paper_b = load_text(
            pair_dir / "abstract_b.txt"
        )

        for strategy in STRATEGIES:

            print(f"Processing {pair_dir.name}: {strategy}")

            prompt = build_prompt(
                strategy, paper_a, paper_b
            )

            output_name = f"{pair_dir.name}_{strategy}"

            try:
                raw_response = llm.generate(prompt)

                # Preserve the original model response
                (RESULTS_DIR / f"{output_name}.raw.txt").write_text(
                    raw_response or "",
                    encoding="utf-8"
                )

                result = json.loads(raw_response)

                if not validate_response(result):
                    raise ValueError("Invalid response structure")

                output_path = RESULTS_DIR / f"{output_name}.json"

                with output_path.open("w", encoding="utf-8") as file:
                    json.dump(
                        result,
                        file,
                        indent=2,
                        ensure_ascii=False
                    )

                print(f"Saved: {output_path.name}")

            except Exception as error:
                print(f"Error: {error}")

    print("Experiments finished.")


if __name__ == "__main__":
    main()