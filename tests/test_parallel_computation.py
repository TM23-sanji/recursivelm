import fast_rlm

QUERY = """You have 3 independent math subproblems. You MUST solve each one using a separate llm_query() call running IN PARALLEL (use asyncio.gather). Do NOT solve them yourself in the main code.

Subproblem 1: Compute 5! (factorial of 5)
Subproblem 2: Compute the sum of squares: 1^2 + 2^2 + ... + 10^2
Subproblem 3: Compute the 10th Fibonacci number (where F(1)=1, F(2)=1)

Pass each subproblem as a clear instruction to llm_query(). Each subagent should return just the numeric answer using FINAL.

Combine all 3 results into a list [fact5, sum_squares, fib10] and return it.

Expected: [120, 385, 55]"""

if __name__ == "__main__":
    result = fast_rlm.run(QUERY, prefix="parallel_computation", verbose=True)
    print("\n" + "=" * 60)
    print("RESULTS:")
    print(result.get("results"))
    print("\nUSAGE:")
    print(result.get("usage"))
    print("\nLOG FILE:")
    print(result.get("log_file"))
