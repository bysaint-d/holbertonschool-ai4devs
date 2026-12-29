# Reflection on AI-Assisted Debugging

## Introduction

During this project, I worked with five buggy code snippets written in Python, JavaScript, and C. My goal was to use AI tools to identify errors, understand their causes, suggest solutions, and verify the corrected code. This experience helped me understand how AI can support debugging while showing why human review is important.

## AI Strengths

AI performed well when identifying common programming errors. Syntax errors, such as a missing colon in a Python function, were easy for AI to recognize and explain. It also identified logical errors, such as using division instead of multiplication. Another example was the TypeError caused by adding a string ("10") to an integer (5). AI explained the type mismatch and suggested converting the string into an integer.

AI was also helpful in identifying an IndexError caused by accessing an element outside the valid list range. Its explanations made it easier to understand why each error occurred.

## AI Weaknesses

Although AI was useful, its suggestions were not always enough to guarantee a correct solution. Some bugs required understanding the intended behavior of the program. For example, an off-by-one error involving range(1, 5) could not be evaluated correctly without knowing that the expected range included the number 5.

AI can also suggest a technically valid solution that does not necessarily match the project's requirements. Therefore, generated fixes must always be checked against the original instructions and expected output.

## Human Role

Human judgment was essential throughout the project. I had to review the original code, understand the expected behavior, apply the suggested changes, and execute the programs to verify the results. I did not accept AI suggestions blindly. Instead, I compared the corrected code with the task requirements and checked whether the errors were resolved.

Testing was especially important because code that looks correct may still produce unexpected results. Understanding the purpose of each program helped me decide whether an AI suggestion was appropriate.

## Conclusion

Overall, AI-assisted debugging made the process faster and helped me understand programming errors more clearly. It was particularly effective at recognizing common syntax, runtime, and data type errors. However, it could not replace human reasoning, testing, and responsibility.

The main lesson I learned is that AI should be treated as a debugging assistant rather than an unquestionable source of truth. In real-world software development, the best approach is to combine AI-generated suggestions with human knowledge, careful code review, and proper testing.
