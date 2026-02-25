from dataset_loader import load_dataset
from profiler import profile_dataset
from llm_engine import ask_llm

def run(file_path: str):
    print("Loading dataset...")
    df = load_dataset(file_path)

    print("Profiling dataset...")
    profile = profile_dataset(df)

    print("Asking LLM for insights...\n")
    insights = ask_llm(profile)

    print("===== DATASET EXPLANATION =====\n")
    print(insights)


if __name__ == "__main__":
    run("data/sample.csv")