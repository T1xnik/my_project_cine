from file_han import load_math_problems, write_results
from math_p import calculate

def main():

    try:
        problems = load_math_problems('math.txt')
        results = [calculate(problem) for problem in problems]
        write_results('results.txt', results)
        print("Решения записаны в файл results.txt")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == '__main__':
    main()


