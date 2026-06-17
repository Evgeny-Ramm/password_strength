import argparse
import string

def check_password_strength(password):
    if len(password) < 8:
        return "weak (слишком короткий)"

    has_digit = False
    has_lower = False
    has_upper = False
    has_special = False

    for character in password:
        if character.isdigit():
            has_digit = True
        elif character.islower():
            has_lower = True
        elif character.isupper():
            has_upper = True
        elif character in string.punctuation:
            has_special = True

    score = 0
    if has_digit:
        score += 1
    if has_lower:
        score += 1
    if has_upper:
        score += 1
    if has_special:
        score += 1

    if score == 4:
        return "strong (все типы символов)"
    elif score >= 2:
        return "medium (несколько типов)"
    else:
        return "weak (один тип или только спецсимволы)"

def main():
    parser = argparse.ArgumentParser(description="Оценка сложности пароля")
    parser.add_argument("password", help="Пароль для проверки")
    args = parser.parse_args()

    strength = check_password_strength(args.password)
    print(f"Сложность пароля: {strength}")

if __name__ == "__main__":
    main()
