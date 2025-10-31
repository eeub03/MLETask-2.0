import re


def is_match(s: str, p: str):
    if re.match(pattern=p, string=s):
        return True
    else:
        return False


def main():
    return is_match("aa", "a")


if __name__ == "__main__":
    print(main())
