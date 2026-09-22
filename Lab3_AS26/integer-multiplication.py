import random
import time


def generate_number_370(num_digits):
    """Generate a random non-negative integer with exactly num_digits digits, as a string."""
    if num_digits == 1:
        return str(random.randint(0, 9))
    first = str(random.randint(1, 9))
    rest = "".join(str(random.randint(0, 9)) for _ in range(num_digits - 1))
    return first + rest


def traditional_multiply_370(num1_str, num2_str):
    """Multiply two non-negative integers given as digit strings, grade-school method. O(n^2)."""
    n1, n2 = len(num1_str), len(num2_str)
    # result digits, least-significant first
    result = [0] * (n1 + n2)

    # reverse so index 0 is the least significant digit
    d1 = num1_str[::-1]
    d2 = num2_str[::-1]

    for i in range(n1):
        digit1 = int(d1[i])
        if digit1 == 0:
            continue
        carry = 0
        for j in range(n2):
            digit2 = int(d2[j])
            pos = i + j
            total = result[pos] + digit1 * digit2 + carry
            result[pos] = total % 10
            carry = total // 10
        # propagate remaining carry
        pos = i + n2
        while carry:
            total = result[pos] + carry
            result[pos] = total % 10
            carry = total // 10
            pos += 1

    # build final string, most significant digit first
    result_str = "".join(str(d) for d in result[::-1])
    result_str = result_str.lstrip("0")
    return result_str if result_str else "0"


def add_strings_370(num1_str, num2_str):
    """Add two non-negative integers given as digit strings."""
    n = max(len(num1_str), len(num2_str))
    d1 = num1_str.zfill(n)[::-1]
    d2 = num2_str.zfill(n)[::-1]

    result = []
    carry = 0
    for i in range(n):
        total = int(d1[i]) + int(d2[i]) + carry
        result.append(total % 10)
        carry = total // 10
    if carry:
        result.append(carry)

    result_str = "".join(str(d) for d in result[::-1])
    return result_str.lstrip("0") or "0"


def sub_strings_370(num1_str, num2_str):
    """Subtract num2_str from num1_str (assumes num1 >= num2), both digit strings."""
    n = len(num1_str)
    d1 = num1_str[::-1]
    d2 = num2_str.zfill(n)[::-1]

    result = []
    borrow = 0
    for i in range(n):
        diff = int(d1[i]) - int(d2[i]) - borrow
        if diff < 0:
            diff += 10
            borrow = 1
        else:
            borrow = 0
        result.append(diff)

    result_str = "".join(str(d) for d in result[::-1])
    return result_str.lstrip("0") or "0"


def pad_number_370(num_str, length):
    """Left-pad a digit string with zeros to the given length."""
    return num_str.zfill(length)


def next_power_of_2_370(n):
    """Smallest power of 2 that is >= n."""
    power = 1
    while power < n:
        power *= 2
    return power


def karatsuba_multiply_370(num1_str, num2_str):
    """Multiply two non-negative integers given as digit strings using Karatsuba's algorithm."""
    # strip any pre-existing leading zeros from the inputs first
    num1_str = num1_str.lstrip("0") or "0"
    num2_str = num2_str.lstrip("0") or "0"

    # pad both operands to the same length, and that length to a power of 2
    n = max(len(num1_str), len(num2_str))
    n = next_power_of_2_370(n)
    num1_str = pad_number_370(num1_str, n)
    num2_str = pad_number_370(num2_str, n)

    result = _karatsuba_370(num1_str, num2_str)
    return result.lstrip("0") or "0"


def _karatsuba_370(num1_str, num2_str):
    """Recursive Karatsuba helper. Pads inputs to equal length before splitting."""
    # equalize lengths in case a recursive add produced an extra carry digit
    n = max(len(num1_str), len(num2_str))
    num1_str = pad_number_370(num1_str, n)
    num2_str = pad_number_370(num2_str, n)

    # base case: single digit multiplication
    if n == 1:
        return str(int(num1_str) * int(num2_str))

    mid = n // 2  # length of the LOW part at this level

    high1, low1 = num1_str[:n - mid], num1_str[n - mid:]
    high2, low2 = num2_str[:n - mid], num2_str[n - mid:]

    # 3 recursive multiplications instead of 4
    z2 = _karatsuba_370(high1, high2)                          # high1 * high2
    z0 = _karatsuba_370(low1, low2)                             # low1 * low2
    sum1 = add_strings_370(high1, low1)
    sum2 = add_strings_370(high2, low2)
    z1_full = _karatsuba_370(sum1, sum2)                        # (high1+low1)*(high2+low2)
    z1 = sub_strings_370(sub_strings_370(z1_full, z2), z0)           # z1_full - z2 - z0

    # result = z2 * 10^(2*mid) + z1 * 10^mid + z0
    result = add_strings_370(
        add_strings_370(z2 + "0" * (2 * mid), z1 + "0" * mid),
        z0,
    )
    return result


if __name__ == "__main__":
    num_digits = 8
    x = generate_number_370(num_digits)
    y = generate_number_370(num_digits)

    print(f"x = {x}")
    print(f"y = {y}")

    product_trad = traditional_multiply_370(x, y)
    print(f"\nx * y (Traditional) = {product_trad}")

    product_karatsuba = karatsuba_multiply_370(x, y)
    print(f"x * y (Karatsuba)   = {product_karatsuba}")

    expected = str(int(x) * int(y))
    print(f"\nTraditional matches Python int multiply: {product_trad == expected}")
    print(f"Karatsuba matches Python int multiply:    {product_karatsuba == expected}")

    # --- Performance comparison across digit counts ---
    print("\n" + "=" * 60)
    print("Performance comparison (n = number of digits, times in seconds)")
    print("=" * 60)
    print(f"{'n':>6} | {'Traditional':>14} | {'Karatsuba':>14} | {'Match':>6}")
    print("-" * 60)

    for digits in [8, 16, 32, 64, 128, 256, 512, 1024]:
        a = generate_number_370(digits)
        b = generate_number_370(digits)

        start = time.perf_counter()
        result_trad = traditional_multiply_370(a, b)
        time_trad = time.perf_counter() - start

        start = time.perf_counter()
        result_karatsuba = karatsuba_multiply_370(a, b)
        time_karatsuba = time.perf_counter() - start

        match = result_trad == result_karatsuba
        print(f"{digits:>6} | {time_trad:>14.6f} | {time_karatsuba:>14.6f} | {str(match):>6}")