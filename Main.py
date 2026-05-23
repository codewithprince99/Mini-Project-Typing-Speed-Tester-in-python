import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "She sells seashells by the seashore.",
    "How much wood would a woodchuck chuck if a woodchuck could chuck wood?",]
    

def measure_accuracy(user_input, target_sentences):
    correct_chars = sum(1 for u, t in zip(user_input, target_sentences) if u == t)
    accuracy = (correct_chars / len(target_sentences)) * 100
    return accuracy

def typing_test():
    target_sentences = random.choice(sentences)
    print("Welcome to the Typing Speed Test!")
    print("Type the following sentences as quickly and accurately as you can:")
    print(target_sentences)
    input("Press Enter to start the test...")
    start_time = time.time()
    user_input = input("\n start typing:\n")
    end_time = time.time()
    time_duration = end_time - start_time
    word_count = len(user_input.split())

    print("Results:")
    print(f"Time taken : {time_duration} second")
    print(f"Word Count: {word_count}")
    print(f"Typing speed: {word_count /( time_duration * 60):.2f} words per minute")
    accuracy=measure_accuracy(user_input, target_sentences)
    print(f"accuracy : {accuracy:.2f}%")



typing_test()    