import time
import httpx

def run_benchmark():
    # The messy prompt to test speed
    payload = {
        "model": "llama3.1",
        "messages": [
            {"role": "user", "content": "Write a 150-word summary explaining why local AI privacy matters."}
        ],
        "stream": False
    }
    
    print("⏳ Sending request to local Ollama instance...")
    start_time = time.time()
    
    # Send a request to Ollama's native API endpoint
    response = httpx.post("http://localhost:11434/api/chat", json=payload, timeout=60.0)
    
    end_time = time.time()
    total_duration = end_time - start_time
    
    if response.status_code == 200:
        data = response.json()
        
        # Pull performance metrics straight from Ollama's metadata response
        # Ollama returns times in nanoseconds, so we divide to convert to seconds
        eval_count = data.get("eval_count", 0)  # Number of tokens generated
        eval_duration = data.get("eval_duration", 1) / 1e9  # Time spent generating tokens
        prompt_eval_duration = data.get("prompt_eval_count", 0) # Time spent reading prompt
        
        # Calculate Tokens Per Second (TPS)
        tokens_per_second = eval_count / eval_duration if eval_duration > 0 else 0
        
        print("\n================ BENCHMARK RESULTS ================")
        print(f"Model Tested:          {payload['model']}")
        print(f"Total Response Time:   {total_duration:.2f} seconds")
        print(f"Actual Generation Time: {eval_duration:.2f} seconds")
        print(f"Tokens Generated:      {eval_count} tokens")
        print(f"🚀 Tokens Per Second:  {tokens_per_second:.2f} tok/sec")
        print("===================================================\n")
    else:
        print(f"❌ Benchmark failed with status code: {response.status_code}")

if __name__ == "__main__":
    # Ensure you pip install httpx if you don't have it
    run_benchmark()