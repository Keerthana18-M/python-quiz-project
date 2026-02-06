def run_quiz():
    score = 0
    total_questions = 0

    try:
        # Open the file in read mode
        with open("qq.txt", "r") as file:
            for line in file:
                # Strip removes extra whitespace/newlines
                # Split separates the line at the comma
                parts = line.strip().split(",")
                
                if len(parts) == 2:
                    question, correct_answer = parts
                    
                    print(f"\nQuestion: {question}")
                    user_answer = input("Your Answer: ")

                    if user_answer.strip().lower() == correct_answer.lower():
                        print("Correct! ✅")
                        score += 1
                    else:
                        print(f"Wrong! ❌ The correct answer is: {correct_answer}")
                    
                    total_questions += 1

        print(f"\n--- Quiz Over ---")
        print(f"Your Final Score: {score}/{total_questions}")

    except FileNotFoundError:
        print("Error: 'qq.txt' not found. Please create the file first!")

if __name__ == "__main__":
    run_quiz()