def greet(name="World"):
    return f"Hello, {name}!"


def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


if __name__ == "__main__":
    print(greet())
    print("Fibonacci(10):", fibonacci(10))
