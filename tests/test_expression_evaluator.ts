import { subagent } from "./src/subagents.ts";
import { resetUsage, getTotalUsage } from "./src/usage.ts";
import { showGlobalUsage } from "./src/ui.ts";

const QUERY = `Write a complete Python program that evaluates arithmetic expressions using Dijkstra's Shunting Yard algorithm.

Your program must:
1. Parse infix expressions with operators: +, -, *, /, ^ (power), and parentheses
2. Convert infix to Reverse Polish Notation (RPN/postfix) using the Shunting Yard algorithm
3. Evaluate the RPN expression
4. Return the final result as a float

Test your implementation with these expressions and print each result:
- "3 + 4 * 2 / ( 1 - 5 ) ^ 2 ^ 3"
- "2 ^ 3 ^ 2"
- "( 1 + 2 ) * ( 3 + 4 )"
- "10 / 2 / 5"
- "5 + 3 * 2 - 8 / 4"

Expected results (approximately):
- 3 + 4 * 2 / ( 1 - 5 ) ^ 2 ^ 3 ≈ 3.00012207
- 2 ^ 3 ^ 2 = 512  (right-associative)
- ( 1 + 2 ) * ( 3 + 4 ) = 21
- 10 / 2 / 5 = 1
- 5 + 3 * 2 - 8 / 4 = 9

Make sure your implementation handles operator precedence correctly:
- ^ has highest precedence (right-associative)
- * and / have medium precedence (left-associative)
- + and - have lowest precedence (left-associative)

Return the results as a dictionary mapping each expression string to its evaluated result.`;

if (import.meta.main) {
    resetUsage();
    const result = await subagent(QUERY);
    showGlobalUsage(getTotalUsage());
    console.log("Result:", result);
}
