import fast_rlm

QUERY = """Problem node_0: A rectangular piece of paper with vertices $A B C D$ is being cut by a pair of scissors. The pair of scissors starts at vertex $A$, and then cuts along the angle bisector of $D A B$ until it reaches another edge of the paper. One of the two resulting pieces of paper has 4 times the area of the other piece. What is the ratio of the longer side of the original paper to the shorter side?
Problem node_1: How many integers between 1 and [For this value use the numerator of the reduced fraction from problem node_0 and add 1995] inclusive share no common factors with 2001?
Problem node_2: Herbert rolls [For this value use a number such that the sum of the prime factors of the answers to node_5, node_6, and node_7 is 6. (Truncate fractional node answers to an integer before considering prime factors)] fair standard dice and computes the product of all of his rolls. If the probability that the product is prime can be expressed as $\\frac{a}{b}$ for relatively prime positive integers $a$ and $b$, compute $[For this value use the answer from problem node_1 and subtract 1132] a+b$.
Problem node_3: Find all pairs $(a, b)$ of positive integers such that $a^{[For this value use the answer from problem node_2 and subtract 675]}+b$ is a multiple of $a b$.
Problem node_5: A positive integer is called [i]fancy[/i] if it can be expressed in the form $$2^{a_1}+2^{a_2}+ \\cdots+ 2^{a_{[For this value use the answer from problem node_2 and subtract 2592]}},$$ where $a_1,a_2, \\cdots, a_{[For this value use the answer from problem node_2 and subtract 2592]}$ are non-negative integers that are not necessarily distinct. Find the smallest positive integer $n$ such that no multiple of $n$ is a [i]fancy[/i] number.
Problem node_4: Thaddeus is given a $[use the exponent of 2 in the second pair from problem node_3 and add use the answer from problem node_2 and subtract 2696] \\times [use the exponent of 2 in the second pair from problem node_3 and add use the answer from problem node_2 and subtract 2696]$ array of integers each between 1 and [use the exponent of 2 in the second pair from problem node_3 and add use the answer from problem node_2 and subtract 2696], inclusive. He is allowed two operations: 1. Choose a row, and subtract 1 from each entry. 2. Chooses a column, and add 1 to each entry. He would like to get an array where all integers are divisible by [use the exponent of 2 in the second pair from problem node_3 and add use the answer from problem node_2 and subtract 2696]. On how many arrays is this possible?
Problem node_6: A convex quadrilateral is drawn in the coordinate plane such that each of its vertices $(x, y)$ satisfies the equations $x^{2}+y^{2}=73$ and $x y=[For this value use the exponent of 2 in the expression 2^{...} - 1 from problem node_5 and subtract 77]$. What is the area of this quadrilateral?
Problem node_7: Flat Albert and his buddy Mike are watching the game on Sunday afternoon. Albert is drinking lemonade from a two-dimensional cup which is an isosceles triangle whose height and base measure [For this value use the answer from problem node_6 and subtract 101] cm and 6 cm; the opening of the cup corresponds to the base, which points upwards. Every minute after the game begins, the following takes place: if $n$ minutes have elapsed, Albert stirs his drink vigorously and takes a sip of height $\\frac{1}{n^{2}} \\mathrm{~cm}$. Shortly afterwards, while Albert is busy watching the game, Mike adds cranberry juice to the cup until it's once again full in an attempt to create Mike's cranberry lemonade. Albert takes sips precisely every minute, and his first sip is exactly one minute after the game begins. After an infinite amount of time, let $A$ denote the amount of cranberry juice that has been poured (in square centimeters). Find the integer nearest $\\frac{27}{\\pi^{2}} A$.
What are the answers to problem node_4, node_2, and node_7?
Return the answers as a single comma-separated list in the format: solution = [answer for node_4, answer for node_2, answer for node_7]."""

if __name__ == "__main__":
    result = fast_rlm.run(QUERY, prefix="math_competition", verbose=True)
    print("\n" + "=" * 60)
    print("RESULTS:")
    print(result.get("results"))
    print("\nUSAGE:")
    print(result.get("usage"))
    print("\nLOG FILE:")
    print(result.get("log_file"))
